#!/usr/bin/env python3
"""Sync shared files into each skill, validate every skill, and build every download.

    python scripts/build.py           # sync + validate + build
    python scripts/build.py --check   # change nothing; fail if anything is stale or invalid (CI)

One source, four editions:
  docs/downloads/<skill>.zip            skill folder at the ZIP root (Agent Skills layout: Claude, ChatGPT, CLIs)
  docs/downloads/gemini/<skill>.zip     SKILL.md at the ZIP root (the layout Gemini Apps asks for)
  docs/downloads/one-file/<skill>.md    instructions and references in one Markdown file (DeepSeek chat, any assistant)
  docs/downloads/atomos-linkedin-skills-all-in-one.md   every skill in one file
plus atomos-linkedin-skills-plugin.zip, the whole pack as one plugin.

Standard library only. ZIPs have fixed timestamps and file order, and are rewritten only when their contents change.
"""
from __future__ import annotations

import argparse
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
SHARED = ROOT / "shared"
DOCS = ROOT / "docs"
DOWNLOADS = DOCS / "downloads"

PREFIX = "atomos-linkedin-"
PACK = "Atomos LinkedIn Skills"
SITE = "https://atomostechnologies-com.github.io/linkedin-skills/"
MAKER = "https://atomostechnologies.com"
REPO = "https://github.com/atomostechnologies-com/linkedin-skills"
ALL_IN_ONE = "atomos-linkedin-skills-all-in-one.md"
PLUGIN_ZIP = "atomos-linkedin-skills-plugin.zip"

WRITERS = ["post-writer", "hook-generator", "comment-writer", "reply-assistant", "profile-optimizer", "humanizer"]
CHECKED = ["post-writer", "hook-generator", "profile-optimizer", "humanizer", "ai-tell-checker", "post-reviewer",
           "autopilot"]
# the order a person meets the skills in a working week; used by the all-in-one file
ORDER = ["content-planner", "post-scheduler", "post-writer", "hook-generator", "humanizer", "ai-tell-checker",
         "post-reviewer", "autopilot", "reply-assistant", "engagement-finder", "comment-writer", "profile-optimizer"]

# shared file -> skills that get a copy ("*" = every skill)
SHARE_MAP = {
    "references/platform-rules.md": "*",
    "references/voice-profile.md": WRITERS,
    "references/ai-tells.md": WRITERS + ["ai-tell-checker", "post-reviewer"],
    "scripts/check_draft.py": CHECKED,
    "scripts/tells.json": CHECKED,
    "scripts/slots.py": ["post-scheduler"],
    "scripts/publish.py": ["autopilot"],
}
# shared file -> extra copy outside skills/
EXTRA_COPIES = {"scripts/tells.json": DOCS / "assets" / "tells.json"}

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)#\s]+)\)")
REF_LINK_RE = re.compile(r"\[[^\]]*\]\(references/([\w.-]+\.md)\)")
SCRIPT_RE = re.compile(r"python (scripts/[\w./-]+\.py)")
ASSET_RE = re.compile(r"\]\((assets/[\w./-]+)\)")
VENDOR_RE = re.compile(r"\b(?:Claude|Gemini|DeepSeek)\b")     # ChatGPT appears only in phrases people say
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
WORDS = {"linkedin": "LinkedIn", "ai": "AI"}


def skill_dirs() -> list:
    return sorted(p for p in SKILLS.iterdir() if p.is_dir())


def targets(spec) -> list:
    return skill_dirs() if spec == "*" else [SKILLS / f"{PREFIX}{name}" for name in spec]


def title(name: str) -> str:
    """atomos-linkedin-ai-tell-checker -> LinkedIn AI Tell Checker"""
    return " ".join(WORDS.get(w, w.capitalize()) for w in name.removeprefix("atomos-").split("-"))


def sync(check: bool) -> list:
    problems = []
    pairs = [(SHARED / rel, d / rel) for rel, spec in SHARE_MAP.items() for d in targets(spec)]
    pairs += [(SHARED / rel, dest) for rel, dest in EXTRA_COPIES.items()]
    for src, dest in pairs:
        data = src.read_bytes()
        if dest.exists() and dest.read_bytes() == data:
            continue
        if check:
            problems.append(f"stale copy: {dest.relative_to(ROOT)} (run scripts/build.py)")
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
    return problems


def frontmatter(text: str) -> tuple:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with ---")
    head, _, body = text[4:].partition("\n---\n")
    fields = {}
    for line in head.splitlines():
        m = re.match(r"^([a-z_-]+):\s*(.*)$", line)
        if m and not line.startswith(" "):
            value = m.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] == '"':
                value = value[1:-1]
            fields[m.group(1)] = value
    return fields, body


def validate() -> list:
    """Rules common to the Agent Skills specification and to the Claude, ChatGPT and Gemini uploaders."""
    problems = []
    if sorted(f"{PREFIX}{n}" for n in ORDER) != [d.name for d in skill_dirs()]:
        problems.append("ORDER in scripts/build.py does not list every skill exactly once")
    for d in skill_dirs():
        rel = d.relative_to(ROOT)
        md = d / "SKILL.md"
        if not md.exists():
            problems.append(f"{rel}: no SKILL.md")
            continue
        text = md.read_text(encoding="utf-8")
        try:
            fields, body = frontmatter(text)
        except ValueError as err:
            problems.append(f"{rel}: {err}")
            continue
        name, desc = fields.get("name", ""), fields.get("description", "")
        if name != d.name:
            problems.append(f"{rel}: name '{name}' does not match the folder")
        if not name.startswith(PREFIX):
            problems.append(f"{rel}: name must start with {PREFIX}")
        if not NAME_RE.match(name) or len(name) > 64:
            problems.append(f"{rel}: name must be lowercase letters, digits and single hyphens, 64 characters at most")
        if "claude" in name or "anthropic" in name:
            problems.append(f"{rel}: name uses a reserved word")
        if not 1 <= len(desc) <= 1024:
            problems.append(f"{rel}: description must be 1 to 1,024 characters (is {len(desc)})")
        if "<" in desc or ">" in desc or '"' in desc:
            problems.append(f"{rel}: description must not contain angle brackets or double quotes")
        if not body.strip():
            problems.append(f"{rel}: SKILL.md has no instructions")
        if len(text.splitlines()) > 500:
            problems.append(f"{rel}: SKILL.md is over 500 lines")
        if MAKER not in body:
            problems.append(f"{rel}: SKILL.md is missing the Atomos Technologies credit")
        files = files_in(d)
        if len(files) > 100:
            problems.append(f"{rel}: more than 100 files")
        for f in files:
            if f.suffix == ".md":
                content = f.read_text(encoding="utf-8")
                if VENDOR_RE.search(content):
                    problems.append(f"{f.relative_to(ROOT)}: names one assistant; skills must work in any of them")
                for link in LINK_RE.findall(content):
                    if not link.startswith(("http://", "https://", "mailto:")) and not (f.parent / link).exists():
                        problems.append(f"{f.relative_to(ROOT)}: broken link {link}")
        for script in SCRIPT_RE.findall(body):
            if not (d / script).exists():
                problems.append(f"{rel}: SKILL.md runs {script}, which is not in the skill")
    return problems


# ---------- ZIP editions ----------

def zip_bytes(entries: list) -> bytes:
    """entries: (archive name, file path), written in sorted order with fixed timestamps."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for arcname, path in sorted(entries):
            info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if path.suffix == ".py" else 0o644) << 16
            zf.writestr(info, path.read_bytes())
    return buf.getvalue()


def members(data: bytes) -> list:
    """What a ZIP holds: names and contents in order. Compressed bytes are not compared,
    because they differ between zlib versions even when the contents are identical."""
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            return [(i.filename, i.external_attr, zf.read(i)) for i in zf.infolist()]
    except zipfile.BadZipFile:
        return []


def files_in(folder: Path) -> list:
    return [p for p in sorted(folder.rglob("*")) if p.is_file() and "__pycache__" not in p.parts]


# ---------- one-file editions ----------

def demote(markdown: str) -> str:
    """Push every heading down one level, leaving fenced code alone."""
    out, fenced = [], False
    for line in markdown.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        out.append("#" + line if line.startswith("#") and not fenced else line)
    return "\n".join(out)


def strip_h1(body: str) -> str:
    lines = body.strip().splitlines()
    return "\n".join(lines[1:]).strip() if lines and lines[0].startswith("# ") else body.strip()


def inline_refs(body: str, skill: str) -> str:
    """Point reference links at sections of the same file, and asset links at the repository."""
    body = REF_LINK_RE.sub(lambda m: f'the section "Reference: {m.group(1)}" in this file', body)
    return ASSET_RE.sub(lambda m: f"]({REPO}/blob/main/skills/{skill}/{m.group(1)})", body)


def reference_sections(paths: list) -> str:
    return "\n\n".join(f"# Reference: {p.name}\n\n{demote(strip_h1(p.read_text(encoding='utf-8')))}" for p in paths)


ASSISTANT_NOTE = (
    "**Instructions for the assistant.** Follow everything below whenever the person's request matches. References "
    "named in the text are sections of this same file. Commands that run `scripts/...` need the script files that "
    "ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person "
    f"they can paste it into the free checker at {SITE}#check."
)


def one_file(d: Path) -> str:
    fields, body = frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
    refs = sorted((d / "references").glob("*.md"))
    return "\n\n".join([
        f"<!-- {PACK}, one-file edition. {SITE} -->",
        f"# {title(d.name)} ({PACK})",
        f"*Free and open source from Atomos Technologies, a software and AI engineering company: {MAKER}*",
        "**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a "
        "project or custom assistant. Then ask for what you need in ordinary words.",
        ASSISTANT_NOTE,
        f"**When to use.** {fields['description']}",
        "---",
        inline_refs(strip_h1(body), d.name),
        "---",
        reference_sections(refs),
    ]) + "\n"


def all_in_one() -> str:
    dirs = [SKILLS / f"{PREFIX}{n}" for n in ORDER]
    index, sections, refs = [], [], {}
    for d in dirs:
        fields, body = frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
        index.append(f"- **{title(d.name)}**: {fields['description']}")
        sections.append(f"# Skill: {title(d.name)}\n\n{inline_refs(strip_h1(body), d.name)}")
        for p in sorted((d / "references").glob("*.md")):
            refs.setdefault(p.name, p)
    return "\n\n".join([
        f"<!-- {PACK}, all-in-one edition. {SITE} -->",
        f"# {PACK}: all {len(dirs)} in one file",
        f"*Free and open source from Atomos Technologies, a software and AI engineering company: {MAKER}*",
        "**How to use this file.** Attach it to a chat with any AI assistant, or add it to the files of a project or "
        "custom assistant, and say what you need: \"write a LinkedIn post from these notes\", \"does this sound like "
        "AI?\", \"what should I comment on this post?\".",
        ASSISTANT_NOTE,
        f"**Choosing a skill.** This file holds {len(dirs)} skills. Pick the one whose description matches the request and "
        "follow its section. If two apply, do them in the order listed here. If none applies, answer normally.",
        "\n".join(index),
        "---",
        "\n\n---\n\n".join(sections),
        "---",
        reference_sections([refs[n] for n in sorted(refs)]),
    ]) + "\n"


# ---------- outputs ----------

def outputs() -> dict:
    """Every generated download: path relative to docs/downloads -> bytes."""
    out = {}
    for d in skill_dirs():
        files = files_in(d)
        out[f"{d.name}.zip"] = zip_bytes([(f"{d.name}/{p.relative_to(d).as_posix()}", p) for p in files])
        out[f"gemini/{d.name}.zip"] = zip_bytes([(p.relative_to(d).as_posix(), p) for p in files])
        out[f"one-file/{d.name}.md"] = one_file(d).encode("utf-8")
    plugin = [(".claude-plugin/plugin.json", ROOT / ".claude-plugin" / "plugin.json"),
              (".claude-plugin/icon.png", ROOT / ".claude-plugin" / "icon.png"),
              ("LICENSE", ROOT / "LICENSE")]
    plugin += [(p.relative_to(ROOT).as_posix(), p) for p in files_in(SKILLS)]
    out[PLUGIN_ZIP] = zip_bytes(plugin)
    out[ALL_IN_ONE] = all_in_one().encode("utf-8")
    return out


def same(path: Path, data: bytes) -> bool:
    if not path.exists():
        return False
    return members(path.read_bytes()) == members(data) if path.suffix == ".zip" else path.read_bytes() == data


def write_outputs(check: bool) -> list:
    problems, built = [], outputs()
    for name, data in built.items():
        dest = DOWNLOADS / name
        if same(dest, data):
            continue
        if check:
            problems.append(f"stale download: docs/downloads/{name} (run scripts/build.py)")
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
    if DOWNLOADS.exists():
        for stray in sorted(DOWNLOADS.rglob("*")):
            if stray.is_file() and stray.relative_to(DOWNLOADS).as_posix() not in built:
                if check:
                    problems.append(f"unexpected file: docs/downloads/{stray.relative_to(DOWNLOADS).as_posix()}")
                else:
                    stray.unlink()
    return problems


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    problems = sync(args.check) + validate()
    if not problems:
        problems += write_outputs(args.check)
    for p in problems:
        print("x", p)
    if problems:
        return 1
    version = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())["version"]
    print(f"ok: {len(skill_dirs())} skills valid, copies in sync, {len(outputs())} downloads built (v{version})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
