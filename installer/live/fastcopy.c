// Copies a folder tree quickly, for the installer. Several files at a time,
// keeping owners, permissions, dates, hard links and extended attributes
// (SELinux labels included). Writes its progress to a small JSON file.
//
//   fastcopy SOURCE TARGET [TOTAL_BYTES PROGRESS_FILE PHASE]
//   fastcopy --count SOURCE      print how many bytes a copy would write
//
// The target can already exist and hold folders. A file that is already there
// is an error: this is for fresh installs, not for syncing.
#define _GNU_SOURCE
#include <dirent.h>
#include <errno.h>
#include <fcntl.h>
#include <pthread.h>
#include <stdarg.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/xattr.h>
#include <time.h>
#include <unistd.h>

#define BUFFER (1 << 20)
#define QUEUE 4096

typedef struct { char *src, *dst; struct stat st; } Item;
typedef struct Inode { dev_t dev; ino_t ino; char *first; struct Inode *next; } Inode;
typedef struct { char *from, *to; } Link;

static Item queue[QUEUE];
static int head, tail, queued, closed;
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t not_empty = PTHREAD_COND_INITIALIZER, not_full = PTHREAD_COND_INITIALIZER;
static atomic_llong bytes, files;
static atomic_int finished;
static int count_only;
static long long total;
static const char *progress_file, *phase;
static time_t started;

static Inode *inodes[1 << 16];
static Link *links; static size_t nlinks, links_cap;
static Item *dirs; static size_t ndirs, dirs_cap;

static void die(const char *fmt, ...) {
    int e = errno;
    va_list ap; va_start(ap, fmt);
    fprintf(stderr, "fastcopy: "); vfprintf(stderr, fmt, ap);
    fprintf(stderr, ": %s\n", strerror(e));
    va_end(ap);
    _exit(1);
}

static void *grow(void *p, size_t used, size_t *cap, size_t size) {
    if (used < *cap) return p;
    *cap = *cap ? *cap * 2 : 1024;
    p = realloc(p, *cap * size);
    if (!p) die("out of memory");
    return p;
}

static char *join(const char *a, const char *b) {
    char *p;
    if (asprintf(&p, "%s/%s", a, b) < 0) die("out of memory");
    return p;
}

// The l* calls work for files, folders and links alike.
static void copy_xattrs(const char *src, const char *dst) {
    char names[16384], value[65536];
    ssize_t len = llistxattr(src, names, sizeof names);
    if (len < 0) { if (errno == ENOTSUP) return; die("%s: reading attributes", src); }
    for (char *n = names; n < names + len; n += strlen(n) + 1) {
        ssize_t v = lgetxattr(src, n, value, sizeof value);
        if (v < 0) { if (errno == ENODATA) continue; die("%s: reading %s", src, n); }
        if (lsetxattr(dst, n, value, v, 0) < 0) die("%s: setting %s", dst, n);
    }
}

static void set_times(const char *dst, const struct stat *st) {
    struct timespec t[2] = { st->st_atim, st->st_mtim };
    if (utimensat(AT_FDCWD, dst, t, AT_SYMLINK_NOFOLLOW) < 0) die("%s: setting dates", dst);
}

static void copy_file(const Item *it, char *buf) {
    const struct stat *st = &it->st;
    if (S_ISLNK(st->st_mode)) {
        char target[8192];
        ssize_t n = readlink(it->src, target, sizeof target - 1);
        if (n < 0) die("%s", it->src);
        target[n] = 0;
        if (symlink(target, it->dst) < 0) die("%s", it->dst);
        if (lchown(it->dst, st->st_uid, st->st_gid) < 0) die("%s: owner", it->dst);
    } else if (S_ISREG(st->st_mode)) {
        int in = open(it->src, O_RDONLY | O_CLOEXEC);
        if (in < 0) die("%s", it->src);
        int out = open(it->dst, O_WRONLY | O_CREAT | O_EXCL | O_CLOEXEC, 0600);
        if (out < 0) die("%s", it->dst);
        ssize_t n;
        while ((n = read(in, buf, BUFFER)) != 0) {
            if (n < 0) { if (errno == EINTR) continue; die("%s", it->src); }
            for (ssize_t done = 0; done < n;) {
                ssize_t w = write(out, buf + done, n - done);
                if (w < 0) { if (errno == EINTR) continue; die("%s", it->dst); }
                done += w;
            }
            bytes += n;
        }
        // Owner first: changing it clears setuid bits and capabilities.
        if (fchown(out, st->st_uid, st->st_gid) < 0) die("%s: owner", it->dst);
        if (fchmod(out, st->st_mode & 07777) < 0) die("%s: permissions", it->dst);
        close(in);
        if (close(out) < 0) die("%s", it->dst);
    } else {
        if (mknod(it->dst, st->st_mode, st->st_rdev) < 0) die("%s", it->dst);
        if (lchown(it->dst, st->st_uid, st->st_gid) < 0) die("%s: owner", it->dst);
    }
    copy_xattrs(it->src, it->dst);
    set_times(it->dst, st);
    files++;
}

static void *worker(void *arg) {
    (void)arg;
    char *buf = malloc(BUFFER);
    if (!buf) die("out of memory");
    for (;;) {
        pthread_mutex_lock(&lock);
        while (!queued && !closed) pthread_cond_wait(&not_empty, &lock);
        if (!queued) { pthread_mutex_unlock(&lock); break; }
        Item it = queue[head];
        head = (head + 1) % QUEUE; queued--;
        pthread_cond_signal(&not_full);
        pthread_mutex_unlock(&lock);
        copy_file(&it, buf);
        free(it.src); free(it.dst);
    }
    free(buf);
    return NULL;
}

static void push(Item it) {
    pthread_mutex_lock(&lock);
    while (queued == QUEUE) pthread_cond_wait(&not_full, &lock);
    queue[tail] = it;
    tail = (tail + 1) % QUEUE; queued++;
    pthread_cond_signal(&not_empty);
    pthread_mutex_unlock(&lock);
}

// Returns the first path seen for this file, or NULL the first time.
static const char *seen(const struct stat *st, const char *dst) {
    Inode **slot = &inodes[(st->st_ino ^ st->st_dev) & 0xffff];
    for (Inode *i = *slot; i; i = i->next)
        if (i->ino == st->st_ino && i->dev == st->st_dev) return i->first;
    Inode *i = malloc(sizeof *i);
    if (!i) die("out of memory");
    *i = (Inode){ st->st_dev, st->st_ino, strdup(dst), *slot };
    *slot = i;
    return NULL;
}

static int by_name(const struct dirent **a, const struct dirent **b) {
    return strcmp((*a)->d_name, (*b)->d_name);
}

static void walk(char *src, char *dst) {
    struct stat st;
    if (lstat(src, &st) < 0) die("%s", src);
    if (!count_only) {
        if (mkdir(dst, 0700) < 0 && errno != EEXIST) die("%s", dst);
        dirs = grow(dirs, ndirs, &dirs_cap, sizeof *dirs);
        dirs[ndirs++] = (Item){ src, dst, st };
    }
    struct dirent **names;
    int n = scandir(src, &names, NULL, by_name);  // same order as on the disc
    if (n < 0) die("%s", src);
    for (int i = 0; i < n; i++) {
        const char *name = names[i]->d_name;
        if (!strcmp(name, ".") || !strcmp(name, "..")) { free(names[i]); continue; }
        char *s = join(src, name), *d = join(dst, name);
        if (lstat(s, &st) < 0) die("%s", s);
        if (S_ISDIR(st.st_mode)) {
            walk(s, d);
        } else {
            const char *first = st.st_nlink > 1 ? seen(&st, d) : NULL;
            if (count_only) {
                if (!first && S_ISREG(st.st_mode)) bytes += st.st_size;
                free(s); free(d);
            } else if (first) {
                links = grow(links, nlinks, &links_cap, sizeof *links);
                links[nlinks++] = (Link){ (char *)first, d };
                free(s);
            } else {
                push((Item){ s, d, st });
            }
        }
        free(names[i]);
    }
    free(names);
}

static void report(void) {
    if (!progress_file) return;
    // Written in place: the web page is served from this same file.
    char text[256];
    int n = snprintf(text, sizeof text,
        "{\"phase\":\"%s\",\"done\":%lld,\"total\":%lld,\"files\":%lld,\"seconds\":%lld}",
        phase, (long long)bytes, total, (long long)files, (long long)(time(NULL) - started));
    while (n < 200) text[n++] = ' ';
    text[n++] = '\n';
    int fd = open(progress_file, O_WRONLY | O_CREAT, 0644);
    if (fd < 0) return;
    if (pwrite(fd, text, n, 0) == n && ftruncate(fd, n) == 0) {}
    close(fd);
}

static void *reporter(void *arg) {
    (void)arg;
    while (!finished) { report(); sleep(1); }
    return NULL;
}

int main(int argc, char **argv) {
    umask(0);
    started = time(NULL);
    if (argc == 3 && !strcmp(argv[1], "--count")) {
        count_only = 1;
        walk(strdup(argv[2]), strdup(""));
        printf("%lld\n", (long long)bytes);
        return 0;
    }
    if (argc != 3 && argc != 6) {
        fprintf(stderr, "Usage: fastcopy SOURCE TARGET [TOTAL_BYTES PROGRESS_FILE PHASE]\n");
        return 2;
    }
    if (argc == 6) { total = atoll(argv[3]); progress_file = argv[4]; phase = argv[5]; }

    long cores = sysconf(_SC_NPROCESSORS_ONLN);
    int n = cores < 2 ? 2 : cores > 8 ? 8 : (int)cores;
    pthread_t workers[8], reporting;
    pthread_create(&reporting, NULL, reporter, NULL);
    for (int i = 0; i < n; i++) pthread_create(&workers[i], NULL, worker, NULL);

    walk(strdup(argv[1]), strdup(argv[2]));

    pthread_mutex_lock(&lock); closed = 1;
    pthread_cond_broadcast(&not_empty); pthread_mutex_unlock(&lock);
    for (int i = 0; i < n; i++) pthread_join(workers[i], NULL);

    for (size_t i = 0; i < nlinks; i++)
        if (link(links[i].from, links[i].to) < 0) die("%s", links[i].to);
    // Folders last, deepest first, so filling them doesn't change their dates.
    for (size_t i = ndirs; i-- > 0;) {
        if (lchown(dirs[i].dst, dirs[i].st.st_uid, dirs[i].st.st_gid) < 0) die("%s: owner", dirs[i].dst);
        if (chmod(dirs[i].dst, dirs[i].st.st_mode & 07777) < 0) die("%s: permissions", dirs[i].dst);
        copy_xattrs(dirs[i].src, dirs[i].dst);
        set_times(dirs[i].dst, &dirs[i].st);
    }
    finished = 1;
    report();
    int fd = open(argv[2], O_RDONLY | O_DIRECTORY);
    if (fd < 0 || syncfs(fd) < 0) die("saving to disk");
    printf("Copied %lld files, %lld bytes in %lld seconds\n",
        (long long)files, (long long)bytes, (long long)(time(NULL) - started));
    return 0;
}
