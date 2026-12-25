#!/usr/bin/env python3
"""Measure a LinkedIn draft and flag the patterns readers associate with machine-written text.

Part of Atomos LinkedIn Skills, by Atomos Technologies (https://atomostechnologies.com).
Standard library only. Reads tells.json from the same folder.

    python check_draft.py draft.txt                 # a post
    python check_draft.py draft.txt --kind comment  # comment | reply | headline | about
    echo "text" | python check_draft.py - --json

This is a writing aid. It counts patterns; it does not detect AI and cannot
predict what any detector will say.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

SENTENCE_RE = re.compile(r"[^.!?\n]+[.!?]*")
HAS_ALNUM_RE = re.compile(r"[A-Za-z0-9]")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")
STYLED_RE = re.compile("[\U0001D400-\U0001D7FF]")
HASHTAG_RE = re.compile(r"(?:^|\s)#[A-Za-z0-9_]+", re.ASCII)
URL_RE = re.compile(r"https?://\S+", re.ASCII)
PARA_SPLIT_RE = re.compile(r"\n[ \t]*\n")
EM_DASH_RE = re.compile("\u2014| -- ")
LEADING_RE = re.compile(r"^[.!?\s]+", re.ASCII)


def load_rules(path: str | None = None) -> dict:
    with open(Path(path) if path else HERE / "tells.json", encoding="utf-8") as fh:
        return json.load(fh)


def normalise(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\u00a0", " ")
    for curly, plain in (("\u2019", "'"), ("\u2018", "'"), ("\u201c", '"'), ("\u201d", '"')):
        text = text.replace(curly, plain)
    return text.strip()


def utf16_len(text: str) -> int:
    """LinkedIn's editor counts like JavaScript does, so emoji count as two."""
    return len(text.encode("utf-16-le")) // 2


def _compile(entry: dict) -> re.Pattern:
    flags = re.ASCII
    if "i" in entry.get("flags", ""):
        flags |= re.IGNORECASE
    if "m" in entry.get("flags", ""):
        flags |= re.MULTILINE
    return re.compile(entry["re"], flags)


def _tidy(hit: str) -> str:
    """A matched span, without leading punctuation or line breaks, for display."""
    return " ".join(LEADING_RE.sub("", hit).split())[:70]


def _scan(text: str, entries: list, kind: str, weight: int) -> list:
    found = []
    for entry in entries:
        hits = [m.group(0) for m in _compile(entry).finditer(text)]
        if hits:
            found.append({
                "type": kind,
                "label": entry["label"],
                "count": len(hits),
                "weight": weight,
                "examples": [_tidy(h) for h in hits[:3]],
            })
    return found


def _sentences(text: str) -> list:
    return [s.strip() for s in SENTENCE_RE.findall(text) if HAS_ALNUM_RE.search(s)]


def analyse(raw: str, kind: str = "post", rules: dict | None = None) -> dict:
    rules = rules or load_rules()
    if kind not in rules["limits"]:
        raise ValueError(f"kind must be one of {sorted(rules['limits'])}")
    weights = rules["weights"]
    text = normalise(raw)

    words = len(text.split())
    paragraphs = [p for p in PARA_SPLIT_RE.split(text) if p.strip()]
    sentences = _sentences(text)
    lengths = [len(s.split()) for s in sentences]
    mean = sum(lengths) / len(lengths) if lengths else 0.0
    spread = math.sqrt(sum((n - mean) ** 2 for n in lengths) / len(lengths)) if lengths else 0.0

    findings = []
    findings += _scan(text, rules["words"], "word", weights["word"])
    findings += _scan(text, rules["phrases"], "phrase", weights["phrase"])
    findings += _scan(text, rules["patterns"], "pattern", weights["pattern"])

    em_dashes = len(EM_DASH_RE.findall(text))
    if em_dashes:
        findings.append({"type": "structure", "label": "em dashes", "count": em_dashes,
                         "weight": weights["em_dash"], "examples": []})
    styled = len(STYLED_RE.findall(text))
    if styled:
        findings.append({"type": "structure", "label": "bold or italic Unicode letters", "count": 1,
                         "weight": weights["styled_text"], "examples": []})
    single = sum(1 for p in paragraphs if len(_sentences(p)) <= 1)
    one_line_ratio = single / len(paragraphs) if paragraphs else 0.0
    if len(paragraphs) >= 6 and one_line_ratio >= 0.85:
        findings.append({"type": "structure", "label": "every paragraph is one line", "count": 1,
                         "weight": weights["one_line_paragraphs"], "examples": []})
    if len(sentences) >= 6 and spread < 2.5:
        findings.append({"type": "structure", "label": "sentences are all about the same length", "count": 1,
                         "weight": weights["even_rhythm"], "examples": []})

    findings.sort(key=lambda f: (-(f["weight"] * f["count"]), f["label"]))
    points = sum(f["weight"] * f["count"] for f in findings)
    density = round(points * 100 / max(words, 40) + 1e-9, 1)
    bands = rules["bands"]
    band = "clean" if density < bands["clean_below"] else ("heavy" if density >= bands["heavy_from"] else "some")

    chars = utf16_len(text)
    limit = rules["limits"][kind]
    first_line = text.split("\n", 1)[0].strip() if text else ""
    result = {
        "kind": kind,
        "chars": chars,
        "limit": limit,
        "remaining": limit - chars,
        "over_limit": chars > limit,
        "words": words,
        "paragraphs": len(paragraphs),
        "sentences": len(sentences),
        "sentence_words_mean": round(mean + 1e-9, 1),
        "sentence_words_spread": round(spread + 1e-9, 1),
        "first_line": first_line,
        "first_line_chars": utf16_len(first_line),
        "hashtags": len(HASHTAG_RE.findall(text)),
        "emojis": len(EMOJI_RE.findall(text)),
        "links": len(URL_RE.findall(text)),
        "em_dashes": em_dashes,
        "findings": findings,
        "points": points,
        "density": density,
        "band": band,
    }
    if kind in ("post", "about"):
        flat = " ".join(text.split())
        result["fold"] = {name: flat[:n] for name, n in rules["fold"].items()}
    return result


BAND_TEXT = {
    "clean": "clean: nothing here stands out as machine-written",
    "some": "some: a few patterns worth a second look",
    "heavy": "heavy: many readers will take this for unedited AI text",
}


def render(r: dict) -> str:
    out = [
        f"{r['kind'].upper()}  {r['chars']} / {r['limit']} characters"
        + (f"  OVER by {-r['remaining']}" if r["over_limit"] else f"  ({r['remaining']} left)"),
        f"{r['words']} words, {r['sentences']} sentences, {r['paragraphs']} paragraphs; "
        f"sentence length {r['sentence_words_mean']} words on average, spread {r['sentence_words_spread']}",
        f"hashtags {r['hashtags']}, emoji {r['emojis']}, links {r['links']}, em dashes {r['em_dashes']}",
    ]
    if "fold" in r:
        out.append(f"First line ({r['first_line_chars']} characters): {r['first_line']}")
        out.append(f"Shown before \"see more\", roughly (phone, {len(r['fold']['mobile'])}): {r['fold']['mobile']}")
    out.append("")
    out.append(f"Tell points per 100 words: {r['density']}  ->  {BAND_TEXT[r['band']]}")
    for f in r["findings"]:
        ex = f"  e.g. {' | '.join(f['examples'])}" if f["examples"] else ""
        out.append(f"  [{f['type']}] {f['label']} x{f['count']}{ex}")
    if not r["findings"]:
        out.append("  no flagged patterns")
    out.append("")
    out.append("Points: stock word 1, stock phrase 2, sentence shape 3.")
    out.append("A count of patterns, not an AI detector. Judge the draft by whether it sounds like you.")
    out.append("Atomos LinkedIn Skills, by Atomos Technologies: https://atomostechnologies-com.github.io/linkedin-skills/")
    return "\n".join(out)


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("file", help="text file to check, or - for stdin")
    ap.add_argument("--kind", default="post", choices=["post", "comment", "reply", "headline", "about"])
    ap.add_argument("--json", action="store_true", help="print the full result as JSON")
    ap.add_argument("--rules", help="path to a different tells.json")
    args = ap.parse_args(argv)
    raw = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf-8")
    result = analyse(raw, args.kind, load_rules(args.rules))
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else render(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
