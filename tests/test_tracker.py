import json
import re
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import tracker  # noqa: E402


class Tracker(unittest.TestCase):
    def test_reads_the_install_test(self):
        log = """2026-12-25T18:50:00.1Z Installed in 5 min 1 s
2026-12-25T18:50:01.1Z Startup finished in 1.2s (kernel) + 20s (userspace) = 23.1s
2026-12-25T18:50:01.2Z Mem:   7000   1800   500
2026-12-25T18:50:01.3Z + /usr/libexec/switchkit/firewall status
2026-12-25T18:50:01.4Z closed
2026-12-25T18:50:01.5Z + nmcli networking
2026-12-25T18:50:01.6Z enabled
2026-12-25T18:50:01.7Z + echo 'TEST press-lockdown'
2026-12-25T18:50:01.8Z TEST press-lockdown
2026-12-25T18:50:01.9Z + nmcli networking
2026-12-25T18:50:02.0Z disabled
2026-12-25T18:50:02.1Z The installed system started."""
        self.assertEqual(tracker.facts(tracker.clean(log)), {
            "Install time": "5 min 1 s", "Startup": "23.1s", "Memory in use": "1800 MB", "Firewall": "closed",
            "Lockdown's shortcut": "works", "Installed system": "starts"})

    def test_a_reminder_is_sent_once(self):
        one = [{"date": "2026-12-29", "text": "Look"}]
        now, later = tracker.due(one, date(2026, 12, 28), [])
        self.assertEqual((len(now), len(later)), (0, 1))
        now, _ = tracker.due(one, date(2026, 12, 30), [])
        self.assertEqual(len(now), 1)
        self.assertEqual(tracker.due(one, date(2026, 12, 31), [now[0][2]]), ([], []))

    def test_a_repeating_one_moves_on(self):
        one = [{"date": "2026-12-01", "text": "Look", "every_days": 7}]
        now, later = tracker.due(one, date(2026, 12, 2), ["2026-12-01 Look"])
        self.assertEqual((now, later[0][0]), ([], date(2026, 12, 8)))

    def test_counts_the_checklist(self):
        text = "# x\n## In 0.6\n- [x] a\n- [ ] **b.** more\n## Moved to 0.7\n  - [ ] c\n"
        self.assertEqual(tracker.checklist(text), [("In 0.6", 1, ["**b.** more"]), ("Moved to 0.7", 0, ["c"])])

    def test_our_reminders_are_readable(self):
        for one in json.loads((ROOT / "docs/reminders.json").read_text()):
            date.fromisoformat(one["date"])
            self.assertFalse(re.search(r"(?i)password|token|2fa", one["text"]))
