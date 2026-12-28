#!/usr/bin/env python3
"""Keeps the "Tracker" issue up to date: builds, the checklist and reminders.
Runs on GitHub (.github/workflows/tracker.yml), once a day and after every build.
It only reads, except for that one issue. It writes a comment, which GitHub sends
by email, when an ISO was tested, something failed or a reminder is due.

  tools/tracker.py CHECKOUT_OF_NEXT          update the issue
  tools/tracker.py CHECKOUT_OF_NEXT --show   print it instead

After a test ISO passes the automatic test it also opens a test sheet for it, from
docs/test-plan.md and the finished lines of the checklist.
"""
import json
import os
import re
import subprocess
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = os.environ.get("GITHUB_REPOSITORY", "esoheil-afk/framewraith")
OWNER = REPO.split("/")[0]
TITLE = "Tracker: builds, checklist and reminders"
STATE = re.compile(r"<!-- state (\{.*?\}) -->", re.S)
COLORS = ["--allow-escape-sequences"] if "--allow-escape-sequences" in subprocess.run(
    ["gh", "api", "--help"], capture_output=True, text=True, check=False).stdout else []
SIGNS = {"ok": "✅", "look": "👀", "fixed": "🔧", "problem": "❌", "unknown": "❔"}
WATCHED = {"build.yml": "System build", "build-iso.yml": "ISO and install test", "single-iso.yml": "Publishing the ISO",
           "rehearsal.yml": "Rehearsal of the weekly build", "upstream.yml": "Watching what we build on",
           "stay-on.yml": "Keeping the weekly build on", "security.yml": "Check for known vulnerabilities"}


def gh(path, *more, body=None, text=False):
    command = ["gh", "api", f"repos/{REPO}/{path}", *more]
    if body is not None:
        command += ["--input", "-"]
    out = subprocess.run(command, input=json.dumps(body) if body is not None else None, capture_output=True, text=True, check=True).stdout
    return out if text else json.loads(out or "null")


def clean(log):
    """A job's log without GitHub's times and the colors."""
    return [re.sub(r"^\S+Z ", "", re.sub(r"\x1b\[[0-9;]*m", "", line)).rstrip() for line in log.splitlines()]


def facts(lines):
    """What the automatic install test found, in a few words each."""
    text = "\n".join(lines)
    out = {}
    for name, pattern in (("Install time", r"^Installed in (.+)$"),
                          ("Startup", r"^Startup finished in .*= (.+?)\s*$"),
                          ("Memory in use", r"^Mem:\s+\d+\s+(\d+)"),
                          ("Firewall", r"^\+ /usr/libexec/switchkit/firewall status\n(\w+)$"),
                          ("Windows from the startup menu", r"^Windows from the startup menu: (\w+)$"),
                          ("Windows from the button", r"^Windows from the button: (\w+)$"),
                          ("Windows drive after the install", r"^Windows drive: (\w+)$"),
                          ("App pictures", r"^\+ find /usr/share/switchkit/welcome/apps.*\n(?:\+ wc -l\n)?(\d+)$")):
        found = re.search(pattern, text, re.M)
        if found:
            out[name] = found[1] + (" MB" if name == "Memory in use" else "")
    # After pressing Lockdown's shortcut the network has to be off.
    after = text.partition("TEST press-lockdown")[2]
    answer = re.search(r"^(enabled|disabled)$", after, re.M)
    if answer:
        out["Lockdown's shortcut"] = "works" if answer[1] == "disabled" else "doesn't work"
    if "The installed system started." in text:
        out["Installed system"] = "starts"
    return out


def why(lines):
    """The lines around the first error."""
    at = next((i for i, line in enumerate(lines) if line.startswith("##[error]")), len(lines))
    return [line.replace("`", "'")[:220] for line in lines[max(0, at - 14):at + 1]]


def checklist(text):
    """Open and finished lines for each part of docs/next-build.md."""
    out = []
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        title = part.splitlines()[0].strip()
        still = re.findall(r"^\s*- \[ \] (.+)$", part, re.M)
        done = len(re.findall(r"^\s*- \[x\] ", part, re.M | re.I))
        if still or done:
            out.append((title, done, still))
    return out


def due(reminders, today, told):
    """Reminders to send now, and what comes next. Each one is sent once per date."""
    now, later = [], []
    for one in reminders:
        day = date.fromisoformat(one["date"])
        every = one.get("every_days")
        while every and f"{day} {one['text']}" in told:
            day += timedelta(days=every)
        key = f"{day} {one['text']}"
        if key in told:
            continue
        (now if day <= today else later).append((day, one["text"], key))
    return sorted(now), sorted(later)


def left_open(body):
    """The lines about new things that nobody has checked on a test sheet, with the version
    they came with. "What every version gets" is on each new sheet anyway."""
    out = []
    for part in re.split(r"^## ", body or "", flags=re.M)[1:]:
        title = part.splitlines()[0].strip()
        from_new = re.fullmatch(r"New in ([\d.]+)", title)
        if from_new or title == "Still to try from earlier versions":
            for line in re.findall(r"^- \[ \] (.+?)\s*$", part, re.M):
                out.append(line if not from_new else f"{line} (new in {from_new[1]})")
    return out


def test_sheet(name, version, plan, checklist_text, rows, earlier=()):
    """What a person has to try before this version can go out."""
    # 0.7.1 is a second try at 0.7, so it has the same list unless it has its own.
    part = next(filter(None, (re.search(rf"^## In {re.escape(one)}\n(.*?)(?=^## |\Z)", checklist_text, re.M | re.S)
                              for one in (version, ".".join(version.split(".")[:2])))), None)
    # What only the build itself does isn't something a person can try.
    new = re.findall(r"^- \[x\] (.+)$", part[1].partition("\nThe build itself:")[0], re.M) if part else []
    return "\n\n".join([
        f"A person tries every line on **{name}** before version {version} is published. Check a line only after seeing it work. "
        "Problems get a comment here and a line in the checklist.",
        "## What the automatic test found", table(rows),
        f"## New in {version}", "\n".join(f"- [ ] {line}" for line in new) or "Nothing on the checklist for this version.",
        *(["## Still to try from earlier versions", "\n".join(f"- [ ] {line}" for line in dict.fromkeys(earlier))] if earlier else []),
        plan.partition("<!-- sheet -->")[2].strip()])


def last_sheet():
    """The newest test sheet, open or closed. Its open lines go on the next one."""
    for one in gh("issues?labels=test-sheet&state=all&sort=created&direction=desc&per_page=10"):
        if "pull_request" not in one and one["title"].startswith("Test sheet: "):
            return one["body"]
    return ""


def upstream_report(run):
    """What tools/upstream.py printed in its own job."""
    for job in gh(f"actions/runs/{run['id']}/jobs")["jobs"]:
        found = re.search(r"^UPSTREAM (\[.*\])$", "\n".join(job_log(job)), re.M)
        if found:
            return json.loads(found[1])
    return []


def newest(workflow, **more):
    """The last finished run that was ours. Runs from other people's copies don't count."""
    query = "&".join(f"{k}={v}" for k, v in {"status": "completed", "per_page": 20, **more}.items())
    for run in gh(f"actions/workflows/{workflow}/runs?{query}")["workflow_runs"]:
        if run["event"] != "pull_request" and run["conclusion"] not in ("skipped", "cancelled") and \
                (run["head_repository"] or {}).get("full_name") == REPO:
            return run
    return None


def job_log(job):
    """A finished job's log. GitHub needs a moment to have it ready."""
    for wait in (0, 10, 20, 30):
        time.sleep(wait)
        try:
            # The logs have color codes. Newer versions of gh want to hear that's fine.
            lines = clean(gh(f"actions/jobs/{job['id']}/logs", *COLORS, text=True))
        except subprocess.CalledProcessError as problem:
            print(f"Log of job {job['id']}: {problem.stderr.strip()[:300]}", file=sys.stderr)
            if "410" in problem.stderr or "403" in problem.stderr:   # deleted, or not allowed
                return []
            continue
        if lines:
            return lines
    return []

def iso(run):
    """Everything about one ISO build, as rows."""
    jobs = {job["name"]: job for job in gh(f"actions/runs/{run['id']}/jobs")["jobs"]}
    rows = {"Result": "Passed" if run["conclusion"] == "success" else "**Failed**", "Built from": f"`{run['head_branch']}`, {run['head_sha'][:7]}"}
    for file in gh(f"actions/runs/{run['id']}/artifacts")["artifacts"]:
        if file["name"].endswith(".iso"):
            rows["File"] = f"[{file['name']}](https://github.com/{REPO}/actions/runs/{run['id']}/artifacts/{file['id']})"
            rows["Size"] = f"{file['size_in_bytes'] / 1e9:.3f} GB ({file['size_in_bytes']:,} bytes)"
            rows["Deleted on"] = file["expires_at"][:10]
        elif "-vm-" in file["name"]:
            rows["VMware folder" + (", two drives" if "with-windows" in file["name"] else "")] = f"[{file['name']}](https://github.com/{REPO}/actions/runs/{run['id']}/artifacts/{file['id']})"
    if "iso" in jobs:
        found = re.search(r"^([0-9a-f]{64})\s+\S+\.iso$", "\n".join(job_log(jobs["iso"])), re.M)
        if found:
            rows["SHA-256"] = f"`{found[1]}`"
    if "try" in jobs:
        rows.update(facts(job_log(jobs["try"])))
    return rows


# What is measured on every ISO, and how much more or less than the one before is
# worth a look, in percent. GitHub's PCs aren't all equally fast, so times get more room.
MEASURED = {"Size": 2, "Install time": 40, "Startup": 40, "Memory in use": 15}
FREE = 10e9   # storage on Cloudflare that costs nothing


def number(name, text):
    """The value as a number: bytes, seconds or MB."""
    if name == "Size":
        found = re.search(r"([\d,]+) bytes", text)
        return int(found[1].replace(",", "")) if found else None
    if name == "Memory in use":
        found = re.match(r"\d+", text)
        return int(found[0]) if found else None
    parts = re.findall(r"([\d.]+)\s*(min|s)", text)
    return round(sum(float(n) * (60 if unit == "min" else 1) for n, unit in parts), 1) if parts else None


def measure(run, rows):
    named = re.match(r"\[([^\]]+)\]", rows.get("File", ""))
    if not named:
        return None
    return {"name": named[1], "kind": "public" if run["head_branch"] == "main" else "test",
            **{name: number(name, rows[name]) for name in MEASURED if name in rows}}


def unusual(new, history):
    """What changed more than it should. A test ISO is only compared with test ISOs:
    public ones are squeezed harder and come out about 500 MB smaller."""
    out = []
    before = next((old for old in reversed(history) if old["kind"] == new["kind"] and old["name"] != new["name"]), None)
    for name, limit in MEASURED.items():
        if before and new.get(name) and before.get(name):
            change = 100 * (new[name] - before[name]) / before[name]
            if abs(change) > limit:
                out.append(f"**{name}** went {'up' if change > 0 else 'down'} {abs(change):.0f}% since {before['name']}.")
    if new.get("Size", 0) > FREE * 0.95:
        out.append(f"**Size** is close to or over the {FREE / 1e9:.0f} GB that's free to store. Look before publishing.")
    return out


def history_table(history):
    lines = ["| ISO | Kind | Size | Install | Startup | Memory |", "|---|---|---|---|---|---|"]
    for one in reversed(history[-12:]):
        install, start, memory = (one.get(n) for n in ("Install time", "Startup", "Memory in use"))
        lines.append(f"| {one['name']} | {one['kind']} | {one['Size'] / 1e9:.3f} GB | " +
                     (f"{int(install // 60)}:{int(install % 60):02d}" if install else "") + " | " +
                     (f"{start:.0f} s" if start else "") + " | " + (f"{memory} MB" if memory else "") + " |")
    return "\n".join(lines)


def failure(run):
    for job in gh(f"actions/runs/{run['id']}/jobs?per_page=50")["jobs"]:
        if job["conclusion"] == "failure":
            step = next((s["name"] for s in job["steps"] if s["conclusion"] == "failure"), "?")
            return f"Stopped at **{job['name']}**, step \"{step}\".\n\n```\n" + "\n".join(why(job_log(job))) + "\n```"
    return "No single step failed. Look at the run."


def table(rows):
    return "\n".join(["| | |", "|---|---|", *(f"| {k} | {v} |" for k, v in rows.items())])


def main(folder, show):
    today = datetime.now(ZoneInfo("America/New_York"))
    old = gh("issues?labels=tracker&state=open&creator=github-actions%5Bbot%5D")
    issue = old[0] if old else None
    found = STATE.search(issue["body"] or "") if issue else None
    state = json.loads(found[1]) if found else {"runs": {}, "told": []}
    first = not found
    comments, builds, sheets = [], [], []
    if "history" not in state:   # the first time: read the ISOs GitHub still has
        runs = gh("actions/workflows/build-iso.yml/runs?status=success&per_page=50")["workflow_runs"]
        state["history"] = [one for run in reversed(runs) if (one := measure(run, iso(run)))]

    upstream = []
    for file, name in WATCHED.items():
        try:
            run = newest(file)
        except subprocess.CalledProcessError:   # a job that isn't on GitHub yet
            continue
        if not run:
            continue
        builds.append(f"| {name} | {'Passed' if run['conclusion'] == 'success' else '**Failed**'} | {run['created_at'][:10]} | "
                      f"`{run['head_branch']}` | [Open]({run['html_url']}) |")
        if state["runs"].get(file) != run["id"]:
            state["runs"][file] = run["id"]
            strange = []
            if file == "build-iso.yml":
                rows = iso(run)
                if run["conclusion"] == "success" and (one := measure(run, rows)):
                    strange = unusual(one, state["history"])
                    if one not in state["history"]:
                        state["history"].append(one)
            if file == "build-iso.yml" and run["conclusion"] == "success" and run["head_branch"] == "next" and not first:
                named = re.match(r"\[(\w+-([\d.]+)-\d+\.iso)\]", rows.get("File", ""))
                if named:
                    sheets.append((f"Test sheet: {named[1]}", test_sheet(named[1], named[2], (folder / "docs/test-plan.md").read_text(),
                                                                         (folder / "docs/next-build.md").read_text(), rows, left_open(last_sheet()))))
            if file == "build-iso.yml" and not first:
                comments.append(f"### An ISO was {'built and tested' if run['conclusion'] == 'success' else 'tried, and it failed'}\n\n" +
                                table(rows) + "\n\n" + ("**Worth a look:**\n" + "\n".join(f"- {line}" for line in strange) if strange else
                                                        "Size, speed and memory are about the same as the last one of its kind.") + ("" if run["conclusion"] == "success" else "\n\n" + failure(run)))
            elif run["conclusion"] != "success" and not first:
                comments.append(f"### {name} failed\n\n[Open the run]({run['html_url']}). {failure(run)}")
        if file == "upstream.yml":
            upstream = upstream_report(run)
    # Each problem is told once, and again only if it went away in between.
    bad = [one["text"] for one in upstream if one["kind"] in ("problem", "look", "fixed")]
    fresh = [text for text in bad if re.sub(r"\d+", "#", text) not in state.get("upstream", [])]
    if fresh:
        comments.append("### Something we build on changed\n\n" + "\n".join(f"- {text}" for text in fresh))
    if upstream:
        state["upstream"] = [re.sub(r"\d+", "#", text) for text in bad]
    weekly = newest("build.yml", event="schedule")
    weekly = f"Last one: {weekly['created_at'][:10]}, {weekly['conclusion']}." if weekly else "None has run yet."

    now, later = due(json.loads((folder / "docs/reminders.json").read_text()), today.date(), state["told"])
    for _day, text, key in now:
        comments.append(f"### Reminder\n\n{text}")
        state["told"].append(key)

    latest = newest("build-iso.yml")
    parts = [f"Updates itself once a day and after every build. Last time: {today:%B %d, %Y, %H:%M} in New York.",
             "## The newest ISO", table(iso(latest)) if latest else "None yet.",
             "## Size and speed", "GitHub's own numbers, from its virtual machine. A change that's too big gets a comment. "
             "Test ISOs are about 500 MB larger than public ones, because they're squeezed less to be ready sooner.", history_table(state["history"]),
             "## Jobs", "| Job | Last result | Date | Branch | |\n|---|---|---|---|---|\n" + "\n".join(builds), f"The automatic weekly build: {weekly}",
             "## What we build on", "\n".join(f"- {SIGNS[one['kind']]} {one['text']}" for one in upstream) or "Not checked yet.",
             "## Reminders", "\n".join(f"- {day:%B %d, %Y}: {text}" for day, text, _ in later) or "None.",
             "## Checklist", f"From [docs/next-build.md](https://github.com/{REPO}/blob/next/docs/next-build.md)."]
    for title, done, still in checklist((folder / "docs/next-build.md").read_text()):
        parts.append(f"**{title}:** {done} written, {len(still)} open")
        if still:
            short = [re.sub(r"\*\*", "", line).split(". ")[0][:110] for line in still]
            parts.append("<details><summary>Open lines</summary>\n\n" + "\n".join(f"- {line}" for line in short) + "\n\n</details>")
    parts.append(f"<!-- state {json.dumps(state)} -->")
    body = "\n\n".join(parts)

    if show:
        print(body, *comments, *(f"{title}\n\n{text}" for title, text in sheets), sep="\n\n=====\n\n")
        return
    if issue:
        gh(f"issues/{issue['number']}", "-X", "PATCH", body={"body": body})
        number = issue["number"]
    else:
        number = gh("issues", body={"title": TITLE, "body": body, "labels": ["tracker"], "assignees": [OWNER]})["number"]
    for text in comments:
        gh(f"issues/{number}/comments", body={"body": text})
    for title, text in sheets:
        gh("issues", body={"title": title, "body": text, "labels": ["test-sheet"], "assignees": [OWNER]})


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), "--show" in sys.argv)
