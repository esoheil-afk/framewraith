#!/usr/bin/env python3
"""The word list for the search on framewraith.com.

  tools/site-search.py          gives every heading an address and writes site/search-data.js
  tools/site-search.py --check  only says if the list is out of date

Run it after every change to a page. Nothing is sent anywhere: the browser searches this list itself.
"""
import html, json, re, sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
NAMES = {"index": "Home", "gaming": "For gaming", "work": "For work and school", "power": "For power users",
         "apps": "Compatibility", "switch": "Switching", "dual-boot": "Next to Windows",
         "windows-drives": "Your Windows drives", "shortcuts": "Shortcuts and tips", "real-pc": "The first real PC", "see-it-run": "See it run", "download": "Try the beta",
         "privacy": "Privacy", "security": "Security", "under-the-hood": "Under the hood", "history": "History", "rescue": "Rescue USB", "trademarks": "Trademarks"}
# More words for a place that people use and the page doesn't
MORE = {"/shortcuts": "keyboard hotkeys keys tricks cheat sheet", "/shortcuts#every-day": "snipping tool screenshot task manager clipboard history", "/privacy#what-i-collect": "telemetry tracking data collection spying personal information", "/privacy#what-your-pc-still-talks-to": "phone home connections servers network traffic",
        "/#can-i-open-shared-folders-and-a-nas": "synology samba smb nas server", "/#how-do-updates-work-and-can-i": "rollback undo recovery revert",
        "/#do-i-need-an-online-account": "local account email sign in", "/under-the-hood#five-layers": "kernel fedora universal blue bazzite kde plasma based on",
        "/dual-boot": "dual boot two systems side by side", "/#can-i-keep-windows": "dual boot two systems", "/#keep-both": "dual boot",
        "/#what-your-pc-needs": "ram memory requirements specs minimum hardware laptop old pc", "/download": "download iso beta get it installer",
        "/switch#n-5-changed-your-mind": "uninstall remove go back to windows", "/switch#n-4-install-it": "how to install setup",
        "/#never-used-linux-just-ask": "contact help support", "/security": "vulnerabilities cve patches", "/rescue": "repair broken pc wont start boot",
        "/windows-drives": "ntfs exfat", "/#is-it-really-free": "price cost", "/#who-makes-this": "sam author developer about"}
SKIP = {"There's more to it", "Not what you're after?", "Every version", "Next", "Works"}
FOUND = re.compile(r"<!-- found: start -->.*?<!-- found: end -->", re.S)   # new every morning, by tools/security.py
HEAD = re.compile(r"<(h1|h2|h3|summary)\b([^>]*)>(.*?)</\1>", re.S)
ROW = re.compile(r"<tr\b([^>]*)>\s*<th scope=\"row\"[^>]*>(.*?)</th>(.*?)</tr>", re.S)


def plain(text):
    text = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", text, flags=re.S)
    text = re.sub(r"<br[^>]*>|</?(p|li|div|td|th|tr|dt|dd|h\d|summary|details|section|ul|ol|table)\b[^>]*>", " ", text)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", text))).strip()


def slug(text, taken):
    base = "-".join(re.findall(r"[a-z0-9]+", plain(text).lower().replace("'", "").replace("\u2019", ""))[:7]) or "part"
    if base[0].isdigit():
        base = "n-" + base
    name, n = base, 2
    while name in taken:
        name, n = f"{base}-{n}", n + 1
    taken.add(name)
    return name


def with_ids(page, text):
    """An address for every heading, and for every row on the Compatibility page. The ones that exist stay."""
    start = text.index("<main")
    top, main = text[:start], text[start:]
    keep = FOUND.findall(main)
    main = FOUND.sub("\0", main)
    taken = set(re.findall(r'\bid="([^"]+)"', text))

    def give(match):
        tag, attrs, inner = match.groups()
        if tag == "h1" or "id=" in attrs or "menu" in attrs:
            return match[0]
        return f'<{tag} id="{slug(inner, taken)}"{attrs}>{inner}</{tag}>'
    main = HEAD.sub(give, main)
    if page == "apps":
        main = ROW.sub(lambda m: m[0] if " id=" in m[1] else m[0].replace("<tr", f'<tr id="{slug(m[2], taken)}"', 1), main)
    for part in keep:
        main = main.replace("\0", part, 1)
    return top + main


def entries(page, text):
    main = FOUND.sub(" ", text[text.index("<main"):text.index("</main>")])
    where = "/" if page == "index" else "/" + page
    out = []
    if page == "apps":
        for attrs, name, rest in ROW.findall(main):
            also = re.search(r'data-also="([^"]*)"', attrs)
            spot = re.search(r'\bid="([^"]+)"', attrs)[1]
            out.append([plain(name), NAMES[page], f"{where}#{spot}", plain(rest), html.unescape(also[1]) if also else ""])
        main = ROW.sub(" ", main)
    marks = list(HEAD.finditer(main))
    for mark, after in zip(marks, marks[1:] + [None]):
        body = plain(main[mark.end():after.start() if after else len(main)])
        spot = re.search(r'\bid="([^"]+)"', mark[2])
        title = {"gaming": "Play your games"}.get(page) if mark[1] == "h1" and page == "gaming" else plain(mark[3])
        if title and title not in SKIP and (body or mark[1] != "h1"):
            url = where + (f"#{spot[1]}" if spot else "")
            out.append([title, NAMES[page], url, body, MORE.get(url, "")])
    return out


def main():
    check, late, found = "--check" in sys.argv, [], []
    for page in NAMES:
        path = SITE / f"{page}.html"
        old = path.read_text()
        new = with_ids(page, old)
        if new != old:
            late.append(path.name)
            if not check:
                path.write_text(new)
        found += entries(page, new)
    gone = set(MORE) - {e[2] for e in found}
    if gone:
        sys.exit("MORE names a place that isn't there anymore: " + ", ".join(sorted(gone)))
    data = "window.searchData=" + json.dumps(found, ensure_ascii=False, separators=(",", ":")) + ";\n"
    path = SITE / "search-data.js"
    if not path.exists() or path.read_text() != data:
        late.append(path.name)
        if not check:
            path.write_text(data)
    if check and late:
        sys.exit("Out of date, run tools/site-search.py: " + ", ".join(late))
    print(f"{len(found)} places to find, {len(data) // 1024} KB")


if __name__ == "__main__":
    main()
