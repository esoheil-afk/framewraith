import json
import sys
import tempfile
import unittest
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import security  # noqa: E402

# The version part of the real record for CVE-2026-99362 (NFS2ROOT).
NFS = {"containers": {"cna": {"metrics": [{"cvssV3_1": {"baseScore": 9.8}}], "affected": [
    {"defaultStatus": "unaffected", "versions": [{"version": "47ee", "lessThan": "aff1", "status": "affected", "versionType": "git"}]},
    {"defaultStatus": "affected", "versions": [
        {"version": "3.16", "status": "affected"},
        {"version": "0", "lessThan": "3.16", "status": "unaffected", "versionType": "semver"},
        {"version": "6.18.61", "lessThanOrEqual": "6.18.*", "status": "unaffected", "versionType": "semver"},
        {"version": "7.3.2", "lessThanOrEqual": "7.3.*", "status": "unaffected", "versionType": "semver"},
        {"version": "7.4", "lessThanOrEqual": "*", "status": "unaffected", "versionType": "original_commit_for_fix"}]}]}}}
UPDATES = """<updates>
<update type="security"><id>FEDORA-1</id><title>openssl-3.5.2-2.fc45</title><issued date="2026-12-20 01:00:00"/>
<references><reference title="CVE-2026-11111 openssl: bad thing"/></references><description>Fixes it</description>
<pkglist><collection><package name="openssl" epoch="1" version="3.5.2" release="2.fc45" arch="x86_64"/></collection></pkglist></update>
<update type="security"><id>FEDORA-2</id><title>httpd</title><issued date="2026-12-20 01:00:00"/><description>CVE-2026-22222</description>
<pkglist><collection><package name="httpd" epoch="0" version="2" release="1" arch="x86_64"/></collection></pkglist></update>
<update type="bugfix"><id>FEDORA-3</id><title>openssl</title><description>CVE-2026-33333</description><pkglist/></update></updates>"""


class Versions(unittest.TestCase):
    def test_versions_compare_like_rpm(self):
        for low, high in (("1.9", "1.10"), ("1.0~rc1", "1.0"), ("1.0", "1.0^git1"), ("1.0^git1", "1.0.1"), ("2.fc44", "2.fc45"), ("1.0a", "1.0.1")):
            self.assertEqual((security.compare_part(low, high), security.compare_part(high, low)), (-1, 1), (low, high))
        self.assertEqual(security.compare("1:1.0-1", "0:9.0-1"), 1)
        self.assertEqual(security.compare("0:1.0-1.fc45", "0:1.0-1.fc45"), 0)

    def test_a_kernel_with_and_without_the_fix(self):
        for version, state in (("7.3.9-ogc1.1.fc45", "fixed"), ("7.3.1-ogc1", "open"), ("6.18.60", "open"), ("6.18.61", "fixed"),
                               ("7.4.0", "fixed"), ("3.10.1", "fixed"), ("7.2.20", "open")):
            self.assertEqual(security.kernel_state(NFS, version), state, version)
        self.assertEqual(security.fixed_in(NFS, "7.3.1"), "7.3.2")
        self.assertIsNone(security.fixed_in(NFS, "7.2.20"))
        self.assertEqual(security.score(NFS), 9.8)
        self.assertEqual(security.kernel_state({"containers": {"cna": {"affected": NFS["containers"]["cna"]["affected"][:1]}}}, "7.3.9"), "unknown")


    def test_a_broken_change_that_was_copied_to_older_kernels(self):
        # The version part of CVE-2026-99388, a bit shorter.
        record = {"containers": {"cna": {"affected": [
            {"defaultStatus": "unaffected", "versions": [
                {"version": "c5aa", "lessThan": "94b9", "status": "affected", "versionType": "git"},
                {"version": "ebdb", "status": "affected", "versionType": "git"},
                {"version": "6.1.52", "lessThan": "6.1.193", "status": "affected", "versionType": "semver"}]},
            {"defaultStatus": "affected", "versions": [
                {"version": "6.6", "status": "affected"},
                {"version": "0", "lessThan": "6.6", "status": "unaffected", "versionType": "semver"},
                {"version": "7.3.2", "lessThanOrEqual": "7.3.*", "status": "unaffected", "versionType": "semver"},
                {"version": "7.4", "lessThanOrEqual": "*", "status": "unaffected", "versionType": "original_commit_for_fix"}]}]}}}
        for version, state in (("7.3.9-ogc1.1.fc45", "fixed"), ("7.3.1", "open"), ("6.1.60", "open"), ("6.1.200", "fixed"), ("5.10.1", "fixed")):
            self.assertEqual(security.kernel_state(record, version), state, version)


class System(unittest.TestCase):
    def test_only_packages_we_have_and_only_security_updates(self):
        updates = security.read_updates(UPDATES)
        self.assertEqual([x["id"] for x in updates], ["FEDORA-1", "FEDORA-2"])
        old = security.system_holes(updates, {"openssl": "1:3.5.2-1.fc45"}, "2026-09-01")
        self.assertEqual(old["CVE-2026-11111"]["state"], "open")
        new = security.system_holes(updates, {"openssl": "1:3.5.2-2.fc45"}, "2026-09-01")
        self.assertEqual(({k: v["state"] for k, v in new.items()}), {"CVE-2026-11111": "fixed"})
        self.assertEqual(security.system_holes(updates, {"openssl": "1:3.5.2-2.fc45"}, "2026-12-25"), {})

    def test_the_list_from_the_build(self):
        got = security.packages({"version": "1"}, ["kernel (none) 7.3.1 a.fc45", "kernel (none) 7.3.9 ogc1.1.fc45", "openssl 1 3 1", "gpg-pubkey (none) 1 1"])
        self.assertEqual((got["kernel"], got["packages"]), ("7.3.9-ogc1.1.fc45", {"kernel": "0:7.3.9-ogc1.1.fc45", "openssl": "1:3-1"}))


class Page(unittest.TestCase):
    ONE = {"cve": "CVE-2026-11111", "part": "openssl", "title": "<script>alert(1)</script> @someone", "state": "open", "score": 9.1,
           "date": "2026-12-20", "fix": "FEDORA-1", "attacks": True}
    BUILD = {"version": "0.7.4", "built": "2026-12-27", "kernel": "7.3.9-ogc1", "fedora": "45", "packages": {}}

    def test_text_from_outside_cant_change_the_page(self):
        with tempfile.TemporaryDirectory() as temp:
            page = Path(temp) / "x.html"
            page.write_text(f"top{security.START}YESTERDAY{security.END}bottom")
            now = datetime(2026, 12, 28, 18, 5, tzinfo=timezone.utc)
            security.write_page(page, [self.ONE, {**self.ONE, "cve": "CVE-2026-99362", "state": "fixed"}], self.BUILD, now)
            security.write_page(page, [self.ONE, {**self.ONE, "cve": "CVE-2026-99362", "state": "fixed"}], self.BUILD, now)
            text = page.read_text()
        self.assertNotIn("<script", text)
        self.assertNotIn("YESTERDAY", text)
        self.assertTrue(text.startswith("top") and text.endswith("bottom"))
        self.assertIn("December 28, 2026, 1:05 PM Eastern", text)
        self.assertIn("NFS2ROOT", text)

    def test_the_issue_tells_new_ones_once(self):
        body, note = security.issue_text([self.ONE], {}, date(2026, 12, 28))
        self.assertIn("New on the list", note)
        self.assertNotIn("@", body)
        first = json.loads(body.split("<!-- state ")[1].split(" -->")[0])
        self.assertEqual(security.issue_text([self.ONE], first, date(2026, 12, 29))[1], "")
        self.assertIn("three weeks", security.issue_text([self.ONE], first, date(2027, 1, 18))[1])


if __name__ == "__main__":
    unittest.main()
