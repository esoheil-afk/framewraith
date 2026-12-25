import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import tracker  # noqa: E402
import upstream  # noqa: E402


def ago(days):
    return (datetime.now(timezone.utc) - timedelta(days=days)).isoformat()


class Upstream(unittest.TestCase):
    def test_an_old_or_moved_system_is_noticed(self):
        self.assertEqual(upstream.image_note("a/b", ago(3), "45.20261220", "45")[0], "ok")
        self.assertEqual(upstream.image_note("a/b", ago(30), "45.20261120", "45")[0], "problem")
        self.assertEqual(upstream.image_note("a/b", ago(3), "46.20270420", "45")[0], "look")

    def test_a_renamed_project_is_told_and_never_followed(self):
        kind, text = upstream.project_note("a/b", "x", {"full_name": "c/b", "archived": False, "pushed_at": ago(1)})
        self.assertEqual(kind, "problem")
        self.assertIn("c/b", text)
        self.assertEqual(upstream.project_note("a/b", "x", {"full_name": "A/B", "archived": True, "pushed_at": ago(1)})[0], "problem")

    def test_a_renamed_app_is_changed_everywhere_and_nothing_else_is(self):
        with tempfile.TemporaryDirectory() as temp:
            for file in upstream.APP_FILES:
                (Path(temp) / file).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / file, Path(temp) / file)
            before = upstream.our_apps(Path(temp))
            names = upstream.renamed(before, {"org.new.Vlc": ["org.videolan.VLC"], "x.y": ["not.ours"]})
            self.assertEqual(names, {"org.videolan.VLC": "org.new.Vlc"})
            upstream.rename(Path(temp), names)
            after = upstream.our_apps(Path(temp))
        self.assertEqual(sorted(before), sorted(a.replace("org.new.Vlc", "org.videolan.VLC") for a in after))

    def test_a_test_sheet_has_the_new_things_and_the_usual_ones(self):
        text = tracker.test_sheet("framewraith-0.6-12252026.iso", "0.6", "why\n<!-- sheet -->\n## Every version\n- [ ] It starts",
                                  "## In 0.6\n- [x] New thing\n## Moved to 0.7\n- [ ] Later\n", {"Result": "Passed"})
        self.assertIn("- [ ] New thing", text)
        self.assertIn("- [ ] It starts", text)
        self.assertNotIn("Later", text)
        self.assertNotIn("why", text)
