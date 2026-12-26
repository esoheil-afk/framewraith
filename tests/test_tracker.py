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

    def test_unchecked_lines_move_to_the_next_sheet(self):
        old = "## New in 0.6\n\n- [x] seen\n- [ ] A lock\n- [ ] Files\n\n## Still to try from earlier versions\n\n- [ ] Old one (new in 0.5)\n\n## Every version\n\n- [ ] Starts\n"
        left = tracker.left_open(old.replace("\n", "\r\n"))
        self.assertEqual(left, ["A lock (new in 0.6)", "Files (new in 0.6)", "Old one (new in 0.5)"])
        new = tracker.test_sheet("x-0.7.iso", "0.7", "<!-- sheet -->\n## Every version\n- [ ] Starts", "## In 0.7\n- [x] Dual boot\n", {}, left)
        self.assertEqual(tracker.left_open(new), ["Dual boot (new in 0.7)", *left])
        self.assertNotIn("Still to try", tracker.test_sheet("x-0.7.iso", "0.7", "", "", {}, tracker.left_open("")))

    def test_a_second_try_has_the_same_list(self):
        sheet = tracker.test_sheet("x-0.7.1.iso", "0.7.1", "", "## In 0.7\n- [x] Dual boot\n", {})
        self.assertIn("## New in 0.7.1\n\n- [ ] Dual boot", sheet)

    def test_our_reminders_are_readable(self):
        for one in json.loads((ROOT / "docs/reminders.json").read_text()):
            date.fromisoformat(one["date"])
            self.assertFalse(re.search(r"(?i)password|token|2fa", one["text"]))

    def test_notices_a_size_that_is_not_normal(self):
        old = [{"name": "a-0.5.iso", "kind": "test", "Size": 8_868_835_328, "Install time": 301.0},
               {"name": "a-0.5.iso", "kind": "public", "Size": 8_358_998_016, "Install time": 252.0}]
        same = {"name": "a-0.6.iso", "kind": "test", "Size": 8_869_820_416, "Install time": 310.0}
        self.assertEqual(tracker.unusual(same, old), [])
        self.assertIn("Size", tracker.unusual({**same, "Size": 9_300_000_000}, old)[0])
        self.assertIn("free", tracker.unusual({**same, "Size": 9_900_000_000}, old)[1])
        self.assertIn("Install time", tracker.unusual({**same, "Install time": 600.0}, old)[0])

    def test_reads_numbers(self):
        self.assertEqual(tracker.number("Size", "8.870 GB (8,869,820,416 bytes)"), 8869820416)
        self.assertEqual(tracker.number("Install time", "4 min 12 s"), 252)
        self.assertEqual(tracker.number("Startup", "22.751s"), 22.8)
        self.assertEqual(tracker.number("Memory in use", "1814 MB"), 1814)
