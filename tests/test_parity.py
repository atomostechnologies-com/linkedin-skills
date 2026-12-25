"""The Python checker (used by the skills) and the JavaScript checker (used by the web page)
must agree exactly. Skipped when Node.js is not installed."""
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared" / "scripts"))

import check_draft  # noqa: E402

NODE = shutil.which("node")
RUNNER = """
const fs = require('fs');
const [checker, rulesFile] = process.argv.slice(-2);
const { analyse } = require(checker);
const rules = JSON.parse(fs.readFileSync(rulesFile, 'utf8'));
const cases = JSON.parse(fs.readFileSync(0, 'utf8'));
process.stdout.write(JSON.stringify(cases.map(c => analyse(c.text, c.kind, rules))));
"""

EXTRA = [
    "",
    "One line only",
    "Emoji \U0001F680 and \u2014 a dash -- twice.\n\n#tag #other https://x.test/a?b=1",
    "\U0001D5D5\U0001D5FC\U0001D5F9\U0001D5F1 text.\r\n\r\nWindows line endings\u00a0here.",
    "No fluff. No jargon. Just results. The secret: show up. Did it work? Yes.",
    "\n\n".join(f"Short line number {n}" for n in range(9)),
    "It\u2019s worth noting that in today\u2019s fast-paced world we navigate the complexities. Thoughts?",
]


@unittest.skipUnless(NODE, "Node.js not installed")
class Parity(unittest.TestCase):
    def test_python_and_javascript_agree(self):
        rules_path = ROOT / "shared" / "scripts" / "tells.json"
        texts = [p.read_text(encoding="utf-8") for p in sorted((ROOT / "tests" / "fixtures").glob("*.txt"))] + EXTRA
        cases = [{"text": t, "kind": k} for t in texts for k in ("post", "comment", "headline", "about")]
        out = subprocess.run([NODE, "-e", RUNNER, str(ROOT / "docs" / "assets" / "checker.js"), str(rules_path)],
                             input=json.dumps(cases), capture_output=True, text=True, check=True).stdout
        from_js = json.loads(out)
        rules = check_draft.load_rules(str(rules_path))
        for case, js in zip(cases, from_js):
            py = check_draft.analyse(case["text"], case["kind"], rules)
            self.assertEqual(py, js, msg=f"differs for {case['kind']}: {case['text'][:50]!r}")

    def test_page_uses_the_same_rules_file(self):
        self.assertEqual((ROOT / "docs" / "assets" / "tells.json").read_bytes(),
                         (ROOT / "shared" / "scripts" / "tells.json").read_bytes())


if __name__ == "__main__":
    unittest.main()
