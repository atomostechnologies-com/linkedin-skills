import re
import subprocess
import sys
import unittest
import zipfile
from datetime import date, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared" / "scripts"))
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
import slots  # noqa: E402


class Slots(unittest.TestCase):
    def test_parse_slot(self):
        self.assertEqual(slots.parse_slot("Tue 09:00"), (1, time(9, 0)))
        self.assertEqual(slots.parse_slot("thursday 12:30"), (3, time(12, 30)))
        with self.assertRaises(SystemExit):
            slots.parse_slot("soon")

    def test_daylight_saving_moves_the_other_zone(self):
        # US clocks go forward on 14 March 2027; India has no daylight saving.
        got = slots.rows([slots.parse_slot("Tue 09:00")], "America/New_York", ["Asia/Kolkata"], date(2027, 3, 8), 2)
        self.assertEqual([r["Asia/Kolkata"] for r in got], ["Tue 09 Mar, 19:30", "Tue 16 Mar, 18:30"])

    def test_day_can_roll_over(self):
        got = slots.rows([slots.parse_slot("Fri 20:00")], "America/Los_Angeles", ["Asia/Kolkata"], date(2027, 1, 4), 1)
        self.assertTrue(got[0]["Asia/Kolkata"].startswith("Sat 09 Jan"))

    def test_table_has_a_column_per_zone(self):
        out = slots.table(slots.rows([slots.parse_slot("Mon 08:00")], "Europe/London", ["Asia/Dubai"], date(2027, 1, 4), 1))
        self.assertIn("| Europe/London | Asia/Dubai |", out)


DOWNLOADS = ROOT / "docs" / "downloads"


class Build(unittest.TestCase):
    def test_repository_is_in_sync_and_valid(self):
        done = subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, msg=done.stdout + done.stderr)

    def test_there_are_twelve_skills(self):
        self.assertEqual(len(build.skill_dirs()), 12)
        self.assertTrue(all(d.name.startswith("atomos-linkedin-") for d in build.skill_dirs()))

    def test_standard_zip_has_the_skill_folder_at_its_root(self):
        for d in build.skill_dirs():
            with zipfile.ZipFile(DOWNLOADS / f"{d.name}.zip") as zf:
                names = zf.namelist()
                self.assertIn(f"{d.name}/SKILL.md", names)
                self.assertTrue(all(n.startswith(f"{d.name}/") for n in names))

    def test_gemini_zip_has_skill_md_at_its_root(self):
        for d in build.skill_dirs():
            with zipfile.ZipFile(DOWNLOADS / "gemini" / f"{d.name}.zip") as zf:
                names = zf.namelist()
                self.assertIn("SKILL.md", names)
                self.assertLessEqual(len(names), 100)
                self.assertFalse(any("__pycache__" in n or n.endswith(".zip") for n in names))

    def test_one_file_editions_stand_alone(self):
        for d in build.skill_dirs():
            text = (DOWNLOADS / "one-file" / f"{d.name}.md").read_text(encoding="utf-8")
            self.assertIn("Atomos Technologies", text)
            self.assertNotIn("](references/", text, msg=d.name)
            self.assertNotIn("](assets/", text, msg=d.name)
            for ref in sorted((d / "references").glob("*.md")):
                self.assertIn(f"# Reference: {ref.name}", text, msg=d.name)

    def test_all_in_one_holds_every_skill_once(self):
        text = (DOWNLOADS / build.ALL_IN_ONE).read_text(encoding="utf-8")
        for d in build.skill_dirs():
            self.assertEqual(text.count(f"# Skill: {build.title(d.name)}\n"), 1, msg=d.name)
        self.assertEqual(text.count("# Reference: platform-rules.md"), 1)

    def test_page_covers_every_assistant(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        choices = re.findall(r'name="uses" id="u-(\w+)" value="(\w+)"', page)
        self.assertEqual([a for a, _ in choices], ["claude", "chatgpt", "gemini", "deepseek", "other"])
        for _, use in choices:
            self.assertEqual(page.count(f'data-for="{use}"'), 1, msg=use)
            self.assertRegex(page, rf"\n    {use}: '", msg=use)

    def test_outputs_are_deterministic(self):
        self.assertEqual(build.outputs(), build.outputs())

    def test_committed_downloads_hold_exactly_what_a_fresh_build_would(self):
        built = build.outputs()
        for name, data in built.items():
            self.assertTrue(build.same(DOWNLOADS / name, data), msg=name)
        on_disk = {p.relative_to(DOWNLOADS).as_posix() for p in DOWNLOADS.rglob("*") if p.is_file()}
        self.assertEqual(on_disk, set(built))

    def test_skills_name_no_single_assistant_and_carry_the_credit(self):
        for d in build.skill_dirs():
            self.assertTrue((d / "references" / "platform-rules.md").exists(), msg=d.name)
            body = (d / "SKILL.md").read_text(encoding="utf-8")
            self.assertNotRegex(body, r"\bClaude\b", msg=d.name)
            self.assertIn("https://atomostechnologies.com", body, msg=d.name)
            self.assertIn("Never add it, or any mention of Atomos Technologies, to text they will publish.", body, msg=d.name)


if __name__ == "__main__":
    unittest.main()
