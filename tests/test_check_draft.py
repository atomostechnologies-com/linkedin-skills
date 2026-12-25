import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared" / "scripts"))

import check_draft  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
RULES = check_draft.load_rules()


def labels(result):
    return {f["label"] for f in result["findings"]}


class Counting(unittest.TestCase):
    def test_emoji_count_as_two_characters(self):
        r = check_draft.analyse("Hi \U0001F600", "post", RULES)
        self.assertEqual(r["chars"], 5)
        self.assertEqual(r["emojis"], 1)

    def test_over_limit_is_reported_per_kind(self):
        text = "a" * 221
        self.assertTrue(check_draft.analyse(text, "headline", RULES)["over_limit"])
        self.assertFalse(check_draft.analyse(text, "post", RULES)["over_limit"])
        self.assertEqual(check_draft.analyse(text, "headline", RULES)["remaining"], -1)

    def test_fold_preview_only_for_posts_and_about(self):
        text = "word " * 100
        post = check_draft.analyse(text, "post", RULES)
        self.assertEqual(len(post["fold"]["mobile"]), 140)
        self.assertEqual(len(post["fold"]["desktop"]), 210)
        self.assertNotIn("fold", check_draft.analyse(text, "comment", RULES))

    def test_hashtags_links_and_first_line(self):
        r = check_draft.analyse("First line here.\n\nBody https://example.com #One #two", "post", RULES)
        self.assertEqual((r["hashtags"], r["links"]), (2, 1))
        self.assertEqual(r["first_line"], "First line here.")

    def test_empty_text_does_not_crash(self):
        r = check_draft.analyse("", "post", RULES)
        self.assertEqual((r["words"], r["density"], r["band"]), (0, 0.0, "clean"))

    def test_unknown_kind_is_refused(self):
        with self.assertRaises(ValueError):
            check_draft.analyse("x", "tweet", RULES)


class Tells(unittest.TestCase):
    def test_generic_ai_draft_is_heavy(self):
        r = check_draft.analyse((FIXTURES / "ai_draft.txt").read_text(encoding="utf-8"), "post", RULES)
        self.assertEqual(r["band"], "heavy")
        for expected in ("leverage", "the result?", "not only ... but", "em dashes",
                         "contrast frame (isn't about X, it's about Y)",
                         "staccato triad (Three. Short. Fragments.)",
                         "bait ending (Thoughts? / Agree?)"):
            self.assertIn(expected, labels(r))

    def test_specific_human_draft_is_clean(self):
        r = check_draft.analyse((FIXTURES / "human_draft.txt").read_text(encoding="utf-8"), "post", RULES)
        self.assertEqual(r["band"], "clean")
        self.assertEqual(r["findings"], [])

    def test_curly_quotes_are_matched(self):
        self.assertIn("in today's ... world", labels(check_draft.analyse("In today\u2019s digital world we ship.", "post", RULES)))

    def test_surname_foster_is_not_flagged(self):
        self.assertNotIn("foster", labels(check_draft.analyse("I met Jane Foster on Tuesday.", "post", RULES)))
        self.assertIn("foster", labels(check_draft.analyse("We foster trust.", "post", RULES)))

    def test_one_line_paragraphs_are_flagged(self):
        text = "\n\n".join(f"This is line number {n} of the post" for n in range(1, 8))
        self.assertIn("every paragraph is one line", labels(check_draft.analyse(text, "post", RULES)))

    def test_unicode_bold_is_flagged(self):
        self.assertIn("bold or italic Unicode letters", labels(check_draft.analyse("\U0001D5D5\U0001D5FC\U0001D5F9\U0001D5F1 claim here", "post", RULES)))

    def test_findings_are_sorted_heaviest_first(self):
        r = check_draft.analyse((FIXTURES / "ai_draft.txt").read_text(encoding="utf-8"), "post", RULES)
        scores = [f["weight"] * f["count"] for f in r["findings"]]
        self.assertEqual(scores, sorted(scores, reverse=True))

    def test_every_rule_compiles_and_has_a_label(self):
        for group in ("words", "phrases", "patterns"):
            for entry in RULES[group]:
                check_draft._compile(entry)
                self.assertTrue(entry["label"])


class CommandLine(unittest.TestCase):
    def run_cli(self, *args, stdin=None):
        return subprocess.run([sys.executable, str(ROOT / "shared" / "scripts" / "check_draft.py"), *args],
                              input=stdin, capture_output=True, text=True, check=True).stdout

    def test_json_output_from_stdin(self):
        out = json.loads(self.run_cli("-", "--kind", "comment", "--json", stdin="A robust point."))
        self.assertEqual(out["kind"], "comment")
        self.assertEqual(out["limit"], 1250)

    def test_text_report_names_the_band_and_says_what_it_is_not(self):
        out = self.run_cli(str(FIXTURES / "ai_draft.txt"))
        self.assertIn("heavy", out)
        self.assertIn("not an AI detector", out)


if __name__ == "__main__":
    unittest.main()
