#!/usr/bin/env python3
"""Publish approved, due posts from a queue folder to LinkedIn through LinkedIn's own API.

    python scripts/publish.py queue/            # dry run: says what would be posted, posts nothing
    python scripts/publish.py queue/ --live     # posts what is approved and due

A queue file is Markdown with a small header:

    ---
    publish_at: 2027-01-05T09:00:00+05:30
    approved: yes
    visibility: PUBLIC
    ---
    The post text, exactly as it will appear.

A file is posted only when all of these hold: approved is yes, publish_at has passed (and not by more
than --max-late-hours), it has no `published:` line, it fits LinkedIn's limit, and the draft checker does
not rate it "heavy". After posting, the script writes `published:` and `published_at:` into the header,
so a file is never posted twice.

The token is read from the LINKEDIN_ACCESS_TOKEN environment variable and is never printed.
Standard library only. Part of Atomos LinkedIn Skills, by Atomos Technologies:
https://atomostechnologies-com.github.io/linkedin-skills/
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_draft  # noqa: E402  (ships next to this file)

API = "https://api.linkedin.com"
HEADER_RE = re.compile(r"\A---\n(.*?)\n---\n?(.*)\Z", re.S)
YES = {"yes", "true"}
VISIBILITY = {"PUBLIC", "CONNECTIONS"}


class QueueError(Exception):
    pass


def parse(path: Path) -> tuple:
    m = HEADER_RE.match(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
    if not m:
        raise QueueError("no header between --- lines")
    fields = {}
    for line in m.group(1).splitlines():
        if line.strip():
            key, sep, value = line.partition(":")
            if not sep:
                raise QueueError(f"header line without a colon: {line!r}")
            fields[key.strip().lower()] = value.strip()
    return fields, m.group(2).strip()


def when(value: str) -> dt.datetime:
    try:
        stamp = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise QueueError(f"publish_at is not a date and time: {value!r}") from None
    if stamp.tzinfo is None:
        raise QueueError("publish_at needs a time zone offset, such as +05:30 or Z")
    return stamp


def decide(path: Path, now: dt.datetime, max_late_hours: float, allow_heavy: bool, rules: dict) -> tuple:
    """-> (status, reason, fields, text); status is one of post, wait, skip, done, error."""
    try:
        fields, text = parse(path)
        if fields.get("published"):
            return "done", f"already posted as {fields['published']}", fields, text
        if fields.get("approved", "").lower() not in YES:
            return "skip", "not approved (set approved: yes after reading it)", fields, text
        if "publish_at" not in fields:
            raise QueueError("no publish_at")
        due = when(fields["publish_at"])
        if fields.get("visibility", "PUBLIC").upper() not in VISIBILITY:
            raise QueueError("visibility must be PUBLIC or CONNECTIONS")
    except QueueError as err:
        return "error", str(err), {}, ""
    if due > now:
        return "wait", f"due {due.isoformat()}", fields, text
    late = (now - due).total_seconds() / 3600
    if late > max_late_hours:
        return "skip", f"{late:.0f} hours late, over the {max_late_hours:.0f}-hour limit; set a new publish_at", fields, text
    if not text:
        return "error", "no post text", fields, text
    report = check_draft.analyse(text, "post", rules)
    if report["over_limit"]:
        return "error", f"{report['chars']} characters, over LinkedIn's {report['limit']}", fields, text
    if report["band"] == "heavy" and not allow_heavy:
        return "skip", f"draft checker rates it heavy ({report['density']} tell points per 100 words); rewrite it", fields, text
    return "post", f"due {due.isoformat()}", fields, text


def call(method: str, url: str, token: str, body: dict | None = None) -> tuple:
    request = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None)
    request.add_header("Authorization", f"Bearer {token}")
    request.add_header("X-Restli-Protocol-Version", "2.0.0")
    if body is not None:
        request.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.status, dict(response.headers), response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, dict(err.headers), err.read().decode("utf-8", "replace")


def header(headers: dict, name: str) -> str:
    return next((v for k, v in headers.items() if k.lower() == name.lower()), "")


def author_urn(token: str, api: str) -> str:
    urn = os.environ.get("LINKEDIN_PERSON_URN", "").strip()
    if urn:
        return urn
    status, _, body = call("GET", f"{api}/v2/userinfo", token)
    if status != 200:
        raise RuntimeError(f"could not read the member id (HTTP {status}); the token may have expired or lack the "
                           "openid and profile scopes. Set LINKEDIN_PERSON_URN to skip this lookup.")
    return f"urn:li:person:{json.loads(body)['sub']}"


def publish(text: str, visibility: str, token: str, author: str, api: str) -> str:
    status, headers, body = call("POST", f"{api}/v2/ugcPosts", token, {
        "author": author,
        "lifecycleState": "PUBLISHED",
        "specificContent": {"com.linkedin.ugc.ShareContent": {
            "shareCommentary": {"text": text}, "shareMediaCategory": "NONE"}},
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": visibility},
    })
    if status != 201:
        raise RuntimeError(f"LinkedIn answered HTTP {status}: {body[:300]}")
    return header(headers, "X-RestLi-Id") or "posted (LinkedIn returned no id)"


def mark(path: Path, post_id: str, now: dt.datetime) -> None:
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    head, _, rest = raw[4:].partition("\n---")
    stamp = now.replace(microsecond=0).isoformat()
    path.write_text(f"---\n{head}\npublished: {post_id}\npublished_at: {stamp}\n---{rest}", encoding="utf-8")


def posted_on(queue: Path, day: dt.date) -> int:
    count = 0
    for path in queue.glob("*.md"):
        try:
            fields, _ = parse(path)
            if fields.get("published_at") and dt.datetime.fromisoformat(fields["published_at"]).astimezone(dt.timezone.utc).date() == day:
                count += 1
        except (QueueError, ValueError):
            continue
    return count


def run(queue: Path, live: bool, now: dt.datetime | None = None, max_per_day: int = 1, max_late_hours: float = 24,
        allow_heavy: bool = False, api: str = API, out=print) -> int:
    """Returns 0 when nothing went wrong, 1 when a file is broken or LinkedIn refused a post."""
    now = now or dt.datetime.now(dt.timezone.utc)
    rules = check_draft.load_rules()
    room = max_per_day - posted_on(queue, now.astimezone(dt.timezone.utc).date())
    failed, token, author = False, os.environ.get("LINKEDIN_ACCESS_TOKEN", "").strip(), None
    files = sorted(p for p in queue.glob("*.md") if p.name.lower() != "readme.md")
    if not files:
        out(f"no queue files in {queue}")
    for path in files:
        status, reason, fields, text = decide(path, now, max_late_hours, allow_heavy, rules)
        if status == "post" and room <= 0:
            status, reason = "wait", f"daily limit of {max_per_day} reached; goes out on the next run after midnight UTC"
        if status == "post" and live:
            try:
                if not token:
                    raise RuntimeError("LINKEDIN_ACCESS_TOKEN is not set")
                author = author or author_urn(token, api)
                post_id = publish(text, fields.get("visibility", "PUBLIC").upper(), token, author, api)
                mark(path, post_id, now)
                room -= 1
                out(f"posted  {path.name}: {post_id}")
            except (RuntimeError, OSError, KeyError, ValueError) as err:
                failed = True
                out(f"FAILED  {path.name}: {err}")
            continue
        if status == "post":
            room -= 1
            out(f"would post  {path.name}: {reason} ({len(text)} characters; dry run, nothing sent)")
            continue
        failed = failed or status == "error"
        out(f"{status:<6}  {path.name}: {reason}")
    expiry = os.environ.get("LINKEDIN_TOKEN_EXPIRES", "").strip()
    if expiry:
        try:
            days = (dt.date.fromisoformat(expiry) - now.date()).days
            if days <= 7:
                out(f"::warning::The LinkedIn token expires in {days} days ({expiry}). Create a new one and update the secret.")
        except ValueError:
            out("::warning::LINKEDIN_TOKEN_EXPIRES is not a date like 2027-03-01")
    return 1 if failed else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Publish approved, due LinkedIn posts from a queue folder.")
    ap.add_argument("queue", type=Path)
    ap.add_argument("--live", action="store_true", help="really post; without this nothing is sent")
    ap.add_argument("--max-per-day", type=int, default=1)
    ap.add_argument("--max-late-hours", type=float, default=24)
    ap.add_argument("--allow-heavy", action="store_true", help="post even if the draft checker rates the text heavy")
    args = ap.parse_args()
    if not args.queue.is_dir():
        print(f"not a folder: {args.queue}")
        return 1
    return run(args.queue, args.live, max_per_day=args.max_per_day, max_late_hours=args.max_late_hours,
               allow_heavy=args.allow_heavy)


if __name__ == "__main__":
    sys.exit(main())
