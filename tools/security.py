#!/usr/bin/env python3
"""Checks the public build against known security holes and writes the Security page.
Runs on GitHub every morning (.github/workflows/security.yml).

  tools/security.py packages IMAGE_INFO.json < "rpm -qa" list > docs/security-build.json
  tools/security.py check            writes site/security.html and security-found.json
  tools/security.py issue            opens, updates or closes the GitHub issue (security-found.json)

Where the answers come from, all public:
  - the Linux kernel: every hole the kernel's own team published in the last 120 days,
    from NIST's list (NVD), and the versions that have the fix, from the CVE record
  - everything else in the system: Fedora's own list of security updates, the same one
    that Fedora's PCs use, compared with the packages in our build
  - which holes are used in real attacks: CISA's list
Only holes with a score of 8.5 or higher (out of 10) are shown.

It can't see: apps from Flathub (they update by themselves), holes without a score,
and holes nobody has reported. The page says so. Never let it say "no known holes".
"""
import gzip
import html
import json
import lzma
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
LIMIT = 8.5
DAYS = 120
SHOWN = 12
KERNEL_TEAM = "416baaa9-dc9f-4396-8d5f-8c081fb06d67"
NVD = "https://services.nvd.nist.gov/rest/json/cves/2.0"
CVE = "https://cveawg.mitre.org/api/cve/"
CISA = "https://raw.githubusercontent.com/cisagov/kev-data/main/known_exploited_vulnerabilities.json"
FEDORA = "https://dl.fedoraproject.org/pub/fedora/linux/updates/{}/Everything/x86_64/"
CVE_ID = re.compile(r"CVE-\d{4}-\d{4,}")
# Holes people hear about by name, in plain words.
KNOWN = {"CVE-2026-99362": "NFS2ROOT. Someone on the network could take over a PC that shares folders over NFS. "
                           "Framewraith doesn't share folders that way unless you set it up."}
START, END = "<!-- found: start -->", "<!-- found: end -->"


def fetch(url, tries=4):
    for turn in range(tries):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "framewraith-security-check (github.com/esoheil-afk/framewraith)"})
            with urllib.request.urlopen(request, timeout=90) as answer:
                return answer.read()
        except urllib.error.HTTPError as error:
            if error.code == 404 or turn == tries - 1:
                raise
        except OSError:
            if turn == tries - 1:
                raise
        time.sleep(10 * (turn + 1))
    return b""


# --- versions ---------------------------------------------------------------

def compare_part(a, b):
    """RPM's own way to compare two versions: -1, 0 or 1."""
    if a == b:
        return 0
    one, two = (re.findall(r"\d+|[a-zA-Z]+|~|\^", x) for x in (a, b))
    for i in range(max(len(one), len(two))):
        x, y = (part[i] if i < len(part) else None for part in (one, two))
        if x == y:
            continue
        if "~" in (x, y):
            return -1 if x == "~" else 1
        if "^" in (x, y):
            if x == "^":
                return 1 if y is None else -1
            return -1 if x is None else 1
        if x is None or y is None:
            return -1 if x is None else 1
        if x.isdigit() and y.isdigit():
            if int(x) != int(y):
                return -1 if int(x) < int(y) else 1
            continue
        if x.isdigit() != y.isdigit():
            return 1 if x.isdigit() else -1
        return -1 if x < y else 1
    return 0


def compare(a, b):
    """Two versions as "epoch:version-release"."""
    def split(text):
        epoch, rest = text.split(":", 1)
        version, release = rest.rsplit("-", 1)
        return epoch, version, release
    for x, y in zip(split(a), split(b)):
        answer = compare_part(x, y)
        if answer:
            return answer
    return 0


def numbers(version):
    return [int(x) for x in re.findall(r"\d+", version.split("-")[0])]


def kernel_state(record, ours):
    """Does a kernel with this version have the hole? Reads the CVE record:
    "fixed", "open", or "unknown" when the record has no version numbers."""
    mine = numbers(ours)

    def hit(entry):
        low, top = numbers(entry["version"]) or [0], entry.get("lessThanOrEqual") or entry.get("lessThan")
        if top is None:
            return len(low) >= 3 and mine[:len(low)] == low
        if top == "*":
            return mine >= low
        if top.endswith(".*"):
            return mine[:len(numbers(top))] == numbers(top) and mine >= low
        return low <= mine < numbers(top) if "lessThan" in entry else low <= mine <= numbers(top)

    # One list has git's own names for changes, sometimes with a few versions between them
    # that say where a broken change was copied to. The other list is the full one, by version.
    full = None
    for listed in record["containers"]["cna"].get("affected", []):
        plain = [v for v in listed.get("versions", []) if v.get("versionType") != "git"]
        if plain and len(plain) == len(listed["versions"]):
            full = full or (listed.get("defaultStatus"), plain)
        elif any(v["status"] == "affected" and hit(v) for v in plain):
            return "open"
    if not full:
        return "unknown"
    found = [v["status"] for v in full[1] if hit(v)]
    if "unaffected" in found:
        return "fixed"
    return "open" if "affected" in found or full[0] != "unaffected" else "fixed"


def fixed_in(record, ours):
    """The version in our own line of kernels that has the fix, or nothing."""
    line = ".".join(str(x) for x in numbers(ours)[:2])
    for listed in record["containers"]["cna"].get("affected", []):
        for entry in listed.get("versions", []):
            if entry.get("lessThanOrEqual") == line + ".*" and entry["status"] == "unaffected":
                return entry["version"]
    return None


def score(record):
    """The highest score in a CVE record, from whoever reported it or from CISA."""
    found = []
    boxes = [record["containers"].get("cna", {}), *record["containers"].get("adp", [])]
    for metric in (m for box in boxes for m in box.get("metrics", [])):
        found += [value["baseScore"] for key, value in metric.items() if key.startswith("cvssV") and "baseScore" in value]
    return max(found, default=None)


# --- where the holes come from ----------------------------------------------

def record(cve):
    try:
        return json.loads(fetch(CVE + cve))
    except (OSError, ValueError):
        return None


def kernel_holes(today):
    """Serious holes that the kernel's own team published lately, newest first."""
    out, start = {}, 0
    since = (today - timedelta(days=DAYS - 1)).strftime("%Y-%m-%dT00:00:00.000")
    until = today.strftime("%Y-%m-%dT23:59:59.000")
    # NIST's own filter for the score leaves out the kernel team's scores, so read them all.
    while True:
        page = json.loads(fetch(f"{NVD}?sourceIdentifier={KERNEL_TEAM}&pubStartDate={since}&pubEndDate={until}&startIndex={start}"))
        for item in page["vulnerabilities"]:
            cve = item["cve"]
            # Some entries under "metrics" aren't scores.
            best = max((m["cvssData"]["baseScore"] for kind in cve.get("metrics", {}).values()
                        for m in kind if "baseScore" in m.get("cvssData", {})), default=0)
            if best >= LIMIT and cve.get("vulnStatus") != "Rejected":
                out[cve["id"]] = {"score": best, "date": cve["published"][:10]}
        start += page["resultsPerPage"]
        if start >= page["totalResults"] or not page["resultsPerPage"]:
            break
        time.sleep(7)
    print(f"{page['totalResults']} kernel holes since {since[:10]}, {len(out)} with a score of {LIMIT} or higher", file=sys.stderr)
    if page["totalResults"] < 100:
        # The kernel team publishes hundreds a month. This few means the question was wrong.
        raise SystemExit("NIST's list of kernel holes looks incomplete. The page stays as it is.")
    return out


def unpack(name, data):
    if name.endswith((".zst", ".zck")):
        return subprocess.run(["zstd", "-dcq"], input=data, capture_output=True, check=True).stdout
    if name.endswith(".xz"):
        return lzma.decompress(data)
    if name.endswith(".gz"):
        return gzip.decompress(data)
    return data


def fedora_updates(release):
    """Fedora's security updates: [{id, date, cves, packages: {name: version}}]."""
    base = FEDORA.format(release)
    index = ET.fromstring(fetch(base + "repodata/repomd.xml"))
    space = {"r": "http://linux.duke.edu/metadata/repo"}
    where = index.find("r:data[@type='updateinfo']/r:location", space).get("href")
    return read_updates(unpack(where, fetch(base + where)))


def read_updates(text):
    out = []
    for update in ET.fromstring(text).iter("update"):
        if update.get("type") != "security":
            continue
        words = " ".join([update.findtext("title") or "", update.findtext("description") or "",
                          *(r.get("title") or "" for r in update.iter("reference"))])
        packages = {p.get("name"): f"{p.get('epoch') or 0}:{p.get('version')}-{p.get('release')}"
                    for p in update.iter("package") if p.get("arch") in ("x86_64", "noarch")}
        issued = update.find("issued")
        out.append({"id": update.findtext("id"), "date": (issued.get("date") if issued is not None else "")[:10],
                    "cves": sorted(set(CVE_ID.findall(words))), "packages": packages})
    return out


def is_kernel(name):
    return name == "kernel" or name.startswith("kernel-")


def system_holes(updates, installed, since):
    """Holes that Fedora fixed in packages we have: {cve: {packages, date, state}}."""
    out = {}
    for update in updates:
        ours = {n: v for n, v in update["packages"].items() if n in installed and not is_kernel(n)}
        if not ours:
            continue
        behind = sorted(n for n, v in ours.items() if compare(installed[n], v) < 0)
        # An old update we have is history. One we don't have matters at any age.
        if not behind and update["date"] < since:
            continue
        for cve in update["cves"]:
            one = out.setdefault(cve, {"packages": min(ours, key=len), "date": update["date"], "state": "fixed", "update": update["id"]})
            if behind:
                one.update(state="open", packages=behind[0], update=update["id"], date=update["date"])
    return out


def check(build, today):
    known = {x["cveID"] for x in json.loads(fetch(CISA))["vulnerabilities"]}
    kernel = kernel_holes(today)
    system = system_holes(fedora_updates(build["fedora"]), build["packages"], (today - timedelta(days=DAYS)).isoformat())
    names = sorted({*kernel, *system})
    print(f"{len(kernel)} kernel holes to look up, {len(system)} in other packages", file=sys.stderr)
    with ThreadPoolExecutor(4) as pool:
        records = dict(zip(names, pool.map(record, names)))
    missing = [n for n in names if records[n] is None]
    if len(missing) > max(5, len(names) // 10):
        raise SystemExit(f"Too many CVE records didn't load: {len(missing)} of {len(names)}")
    found = []
    for cve in names:
        entry = records[cve]
        title = ((entry or {}).get("containers", {}).get("cna", {}).get("title") or "").strip()
        if cve in kernel:
            state = kernel_state(entry, build["kernel"]) if entry else "unknown"
            found.append({"cve": cve, "part": "Linux kernel", "title": title, "state": state, **kernel[cve],
                          "fix": fixed_in(entry, build["kernel"]) if entry else None, "attacks": cve in known})
            continue
        points = score(entry) if entry else None
        if points is None or points < LIMIT:
            # A hole that's used in attacks and still open counts, whatever its score.
            if not (cve in known and system[cve]["state"] == "open"):
                continue
        one = system[cve]
        found.append({"cve": cve, "part": one["packages"], "title": title, "state": one["state"], "score": points,
                      "date": one["date"], "fix": one["update"], "attacks": cve in known})
    found.sort(key=lambda x: (x["date"], x["cve"]), reverse=True)
    return found


# --- the page ---------------------------------------------------------------

def nice(day):
    day = date.fromisoformat(day[:10])
    return f"{day:%B} {day.day}, {day.year}"


def row(one):
    link = f'<a href="https://nvd.nist.gov/vuln/detail/{one["cve"]}">{one["cve"]}</a>'
    title = KNOWN.get(one["cve"]) or one["title"] or "No short description yet"
    title = title if len(title) <= 170 else title[:167].rsplit(" ", 1)[0] + "..."
    if one["state"] == "fixed":
        state = "<strong>Fixed</strong>"
    elif one["state"] == "unknown":
        state = "Can't tell yet: the record has no version numbers"
    elif one["fix"]:
        state = '<strong class="wait">Fix is out,</strong> in one of the next builds'
    else:
        state = '<strong class="wait">Waiting</strong> for a fix from the kernel team'
    attacks = ' <span class="wait">Used in real attacks.</span>' if one["attacks"] else ""
    points = f'{one["score"]:.1f}' if one["score"] is not None else "None"
    return (f'      <tr><th scope="row">{link}<br><span class="when">{nice(one["date"])}</span></th>'
            f'<td data-on="Part">{html.escape(one["part"])}</td><td data-on="What it is">{html.escape(title)}{attacks}</td>'
            f'<td data-on="Score">{points}</td><td data-on="This build">{state}</td></tr>')


def table(rows, caption, more=""):
    return (f'  <details class="list"><summary>{caption}</summary>\n  <table class="cves">\n    <thead><tr><th scope="col">Number</th><th scope="col">Part</th>'
            '<th scope="col">What it is</th><th scope="col">Score</th><th scope="col">This build</th></tr></thead>\n    <tbody>\n'
            + "\n".join(row(x) for x in rows) + "\n    </tbody>\n  </table>\n" + (f'  <p class="small">{more}</p>\n' if more else "") + "  </details>")


def section(found, build, now):
    late = sorted((x for x in found if x["state"] != "fixed"), key=lambda x: (not x["attacks"], -(x["score"] or 0), x["cve"]))
    fixed = [x for x in found if x["state"] == "fixed"]
    # The ones people hear about stay on the page, also when newer ones push them down.
    shown = fixed[:SHOWN] + [x for x in fixed[SHOWN:] if x["cve"] in KNOWN or x["attacks"]][:4]
    clock = now.astimezone(ZoneInfo("America/New_York"))
    when = f"{nice(clock.date().isoformat())}, {clock:%I:%M %p}".replace(" 0", " ") + " Eastern"
    text = [f'''  <dl class="spec">
      <div><dt>Last checked</dt><dd>{when}</dd></div>
      <div><dt>Build</dt><dd>{html.escape(build["version"])}, from {nice(build["built"])}</dd></div>
      <div><dt>Linux kernel</dt><dd>{html.escape(build["kernel"].split("-")[0])}</dd></div>
      <div><dt>Serious ones, last {DAYS} days</dt><dd>{len(found)}</dd></div>
      <div><dt>Fixed in this build</dt><dd>{len(fixed)}</dd></div>
      <div><dt>Not in this build yet</dt><dd>{len(late)}</dd></div>
    </dl>''']
    if late:
        text.append(table(late[:40], f"See the {len(late)} that aren't fixed in this build yet" if len(late) > 1 else "See the one that isn't fixed in this build yet",
                          f"And {len(late) - 40} more." if len(late) > 40 else ""))
    else:
        text.append("  <p>Everything on today's list is fixed in this build. That covers what this check can see. It's not a promise that nothing else is wrong.</p>")
    if shown:
        text.append(table(shown, "See the newest ones that are fixed",
                          f"And {len(fixed) - len(shown)} more that are fixed." if len(fixed) > len(shown) else ""))
    return "\n".join(text)


def write_page(page, found, build, now):
    old = page.read_text()
    before, rest = old.split(START)
    after = rest.split(END)[1]
    page.write_text(f"{before}{START}\n{section(found, build, now)}\n  {END}{after}")


def packages(info, lines):
    """What's in the build, from "rpm -qa" with NAME EPOCH VERSION RELEASE."""
    installed = {}
    for line in lines:
        name, epoch, version, release = line.split()
        text = f"{0 if epoch == '(none)' else epoch}:{version}-{release}"
        if name not in installed or compare(installed[name], text) < 0:
            installed[name] = text
    installed.pop("gpg-pubkey", None)
    return {**info, "kernel": installed["kernel"].split(":")[1], "packages": dict(sorted(installed.items()))}


# --- the issue on GitHub ----------------------------------------------------

def issue_text(late, first, today):
    """The issue's text, and what's worth an email. "first" says when each one was seen first."""
    seen = {x["cve"]: first.get(x["cve"], today.isoformat()) for x in late}
    new = [x for x in late if x["cve"] not in first]
    # From three weeks on, every three days: the goal of 30 days is close.
    waited = {x["cve"]: (today - date.fromisoformat(seen[x["cve"]])).days for x in late}
    old = [x for x in late if waited[x["cve"]] >= 21 and waited[x["cve"]] % 3 == 0]
    def line(one):
        title = re.sub(r"[`@<>|\n]", " ", one["title"])[:120]
        state = "the fix is out, our next builds bring it" if one["fix"] else "no fix for our kernel yet, or the record doesn't say"
        return (f"- [{one['cve']}](https://nvd.nist.gov/vuln/detail/{one['cve']}), score {one['score']}, `{one['part']}`: `{title}`. "
                f"{state}. On this list since {seen[one['cve']]}.{' **Used in real attacks.**' if one['attacks'] else ''}")
    body = "\n\n".join(["Serious known vulnerabilities (8.5 or higher) that aren't fixed in the build PCs update to. "
                        "Checked every morning by `tools/security.py`, and shown on https://framewraith.com/security.",
                        "The goal: a fix is in our build within 30 days after it comes out. The weekly build picks it up by itself.",
                        "\n".join(line(x) for x in late) or "Nothing on the list today.",
                        f"<!-- state {json.dumps(seen)} -->"])
    note = "\n\n".join(f"{words}\n" + "\n".join(line(x) for x in some) for words, some in
                       (("New on the list:", new), ("On the list for three weeks. Look at why our builds don't have it yet:", old)) if some)
    return body, note


def issue(late, today):
    repo = os.environ["GITHUB_REPOSITORY"]

    def gh(path, method="GET", body=None):
        command = ["gh", "api", "-X", method, f"repos/{repo}/{path}", *(["--input", "-"] if body else [])]
        return json.loads(subprocess.run(command, input=json.dumps(body) if body else None, capture_output=True, text=True, check=True).stdout or "null")

    ours = [x for x in gh("issues?labels=security-check&state=open") if x["user"]["login"] == "github-actions[bot]"]
    if not ours and not late:
        return
    state = re.search(r"<!-- state (\{.*?\}) -->", ours[0]["body"] or "") if ours else None
    body, note = issue_text(late, json.loads(state[1]) if state else {}, today)
    if not ours:
        gh("issues", "POST", {"title": "Security: serious vulnerabilities our build still has", "labels": ["security-check"],
                              "body": body, "assignees": [repo.split("/")[0]]})
        return
    where = f"issues/{ours[0]['number']}"
    gh(where, "PATCH", {"body": body, "state": "open" if late else "closed"})
    if note:
        gh(where + "/comments", "POST", {"body": note})


def main(words):
    if words[:1] == ["packages"]:
        print(json.dumps(packages(json.loads(Path(words[1]).read_text()), sys.stdin.read().splitlines()), indent=0))
        return
    if words[:1] == ["issue"]:
        issue(json.loads(Path("security-found.json").read_text()), datetime.now(timezone.utc).date())
        return
    build = json.loads((ROOT / "docs/security-build.json").read_text())
    now = datetime.now(timezone.utc)
    found = check(build, now.date())
    late = [x for x in found if x["state"] != "fixed"]
    if (ROOT / "site/security.html").exists():
        write_page(ROOT / "site/security.html", found, build, now)
    Path("security-found.json").write_text(json.dumps(late, indent=1))
    print(f"{len(found)} serious holes, {len(late)} not fixed in our build")
    for one in late:
        print(one["cve"], one["part"], one["score"], one["state"], one["fix"], "ATTACKS" if one["attacks"] else "", one["title"][:90])


if __name__ == "__main__":
    main(sys.argv[1:])
