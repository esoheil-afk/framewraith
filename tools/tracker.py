#!/usr/bin/env python3
"""Keeps the "Tracker" issue up to date: builds, the checklist and reminders.
Runs on GitHub (.github/workflows/tracker.yml), once a day and after every build.
It only reads, except for that one issue. It writes a comment, which GitHub sends
by email, when an ISO was tested, something failed or a reminder is due.

  tools/tracker.py CHECKOUT_OF_NEXT          update the issue
  tools/tracker.py CHECKOUT_OF_NEXT --show   print it instead
"""
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = os.environ.get("GITHUB_REPOSITORY", "esoheil-afk/framewraith")
OWNER = REPO.split("/")[0]
TITLE = "Tracker: builds, checklist and reminders"
STATE = re.compile(r"<!-- state (\{.*?\}) -->", re.S)
WATCHED = {"build.yml": "System build", "build-iso.yml": "ISO and install test", "single-iso.yml": "Publishing the ISO",
           "stay-on.yml": "Keeping the weekly build on"}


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


def newest(workflow, **more):
    """The last finished run that was ours. Runs from other people's copies don't count."""
    query = "&".join(f"{k}={v}" for k, v in {"status": "completed", "per_page": 20, **more}.items())
    for run in gh(f"actions/workflows/{workflow}/runs?{query}")["workflow_runs"]:
        if run["event"] != "pull_request" and run["conclusion"] not in ("skipped", "cancelled") and \
                (run["head_repository"] or {}).get("full_name") == REPO:
            return run
    return None


def job_log(job):
    try:
        return clean(gh(f"actions/jobs/{job['id']}/logs", text=True))
    except subprocess.CalledProcessError:   # GitHub deletes old ones
        return []


def iso(run):
    """Everything about one ISO build, as rows."""
    jobs = {job["name"]: job for job in gh(f"actions/runs/{run['id']}/jobs")["jobs"]}
    rows = {"Result": "Passed" if run["conclusion"] == "success" else "**Failed**", "Built from": f"`{run['head_branch']}`, {run['head_sha'][:7]}"}
    for file in gh(f"actions/runs/{run['id']}/artifacts")["artifacts"]:
        if file["name"].endswith(".iso"):
            rows["File"] = f"[{file['name']}](https://github.com/{REPO}/actions/runs/{run['id']}/artifacts/{file['id']})"
            rows["Size"] = f"{file['size_in_bytes'] / 1e9:.2f} GB"
            rows["Deleted on"] = file["expires_at"][:10]
    if "iso" in jobs:
        found = re.search(r"^([0-9a-f]{64})\s+\S+\.iso$", "\n".join(job_log(jobs["iso"])), re.M)
        if found:
            rows["SHA-256"] = f"`{found[1]}`"
    if "try" in jobs:
        rows.update(facts(job_log(jobs["try"])))
    return rows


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
    comments, builds = [], []

    for file, name in WATCHED.items():
        run = newest(file)
        if not run:
            continue
        builds.append(f"| {name} | {'Passed' if run['conclusion'] == 'success' else '**Failed**'} | {run['created_at'][:10]} | "
                      f"`{run['head_branch']}` | [Open]({run['html_url']}) |")
        if state["runs"].get(file) != run["id"]:
            state["runs"][file] = run["id"]
            if file == "build-iso.yml" and not first:
                comments.append(f"### An ISO was {'built and tested' if run['conclusion'] == 'success' else 'tried, and it failed'}\n\n" +
                                table(iso(run)) + ("" if run["conclusion"] == "success" else "\n\n" + failure(run)))
            elif run["conclusion"] != "success" and not first:
                comments.append(f"### {name} failed\n\n[Open the run]({run['html_url']}). {failure(run)}")
    weekly = newest("build.yml", event="schedule")
    weekly = f"Last one: {weekly['created_at'][:10]}, {weekly['conclusion']}." if weekly else "None has run yet."

    now, later = due(json.loads((folder / "docs/reminders.json").read_text()), today.date(), state["told"])
    for _day, text, key in now:
        comments.append(f"### Reminder\n\n{text}")
        state["told"].append(key)

    latest = newest("build-iso.yml")
    parts = [f"Updates itself once a day and after every build. Last time: {today:%B %d, %Y, %H:%M} in New York.",
             "## The newest ISO", table(iso(latest)) if latest else "None yet.",
             "## Jobs", "| Job | Last result | Date | Branch | |\n|---|---|---|---|---|\n" + "\n".join(builds), f"The automatic weekly build: {weekly}",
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
        print(body, *comments, sep="\n\n=====\n\n")
        return
    if issue:
        gh(f"issues/{issue['number']}", "-X", "PATCH", body={"body": body})
        number = issue["number"]
    else:
        number = gh("issues", body={"title": TITLE, "body": body, "labels": ["tracker"], "assignees": [OWNER]})["number"]
    for text in comments:
        gh(f"issues/{number}/comments", body={"body": text})


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]), "--show" in sys.argv)
