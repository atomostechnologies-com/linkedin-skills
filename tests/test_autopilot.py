"""The autopilot publisher, run against a stand-in for LinkedIn's API on localhost. No real request leaves this machine."""
import datetime as dt
import http.server
import json
import os
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared" / "scripts"))
import publish  # noqa: E402

NOW = dt.datetime(2027, 1, 5, 4, 0, tzinfo=dt.timezone.utc)   # 09:30 in India
GOOD = """Two of our junior engineers were stuck for days in June, and nobody noticed.

We had just moved our 12-person team's daily stand-up into Slack. It saved about five hours a week.

We kept the written updates and added one 15-minute call on Wednesdays."""
HEAVY = "In today's fast-paced world, communication isn't just about speaking. It's about listening. I'm thrilled to share three key lessons that truly transformed our journey."


class FakeLinkedIn(http.server.BaseHTTPRequestHandler):
    calls, status = [], 201

    def log_message(self, *args):
        pass

    def do_GET(self):
        FakeLinkedIn.calls.append(("GET", self.path, dict(self.headers), None))
        body = json.dumps({"sub": "abc123"}).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        FakeLinkedIn.calls.append(("POST", self.path, dict(self.headers), data))
        body = b"{}" if FakeLinkedIn.status == 201 else b'{"message":"token expired"}'
        self.send_response(FakeLinkedIn.status)
        if FakeLinkedIn.status == 201:
            self.send_header("X-RestLi-Id", "urn:li:share:7000000000000000001")
        self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)


class Autopilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), FakeLinkedIn)
        cls.api = f"http://127.0.0.1:{cls.server.server_port}"
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        FakeLinkedIn.calls, FakeLinkedIn.status = [], 201
        self.tmp = tempfile.TemporaryDirectory()
        self.queue = Path(self.tmp.name)
        self.lines = []
        os.environ["LINKEDIN_ACCESS_TOKEN"] = "test-token-not-real"
        os.environ.pop("LINKEDIN_PERSON_URN", None)
        os.environ.pop("LINKEDIN_TOKEN_EXPIRES", None)

    def tearDown(self):
        self.tmp.cleanup()
        os.environ.pop("LINKEDIN_ACCESS_TOKEN", None)

    def add(self, name, at="2027-01-05T09:00:00+05:30", approved="yes", text=GOOD, extra=""):
        path = self.queue / name
        path.write_text(f"---\npublish_at: {at}\napproved: {approved}\n{extra}---\n{text}\n", encoding="utf-8")
        return path

    def run_it(self, live=True, now=NOW, **kw):
        return publish.run(self.queue, live, now=now, api=self.api, out=self.lines.append, **kw)

    def posts(self):
        return [c for c in FakeLinkedIn.calls if c[0] == "POST"]

    def test_dry_run_sends_nothing(self):
        path = self.add("a.md")
        self.assertEqual(self.run_it(live=False), 0)
        self.assertEqual(FakeLinkedIn.calls, [])
        self.assertIn("would post", self.lines[0])
        self.assertNotIn("published:", path.read_text())

    def test_live_run_posts_the_exact_text_and_marks_the_file(self):
        path = self.add("a.md")
        self.assertEqual(self.run_it(), 0)
        method, url, headers, body = self.posts()[0]
        self.assertEqual(url, "/v2/ugcPosts")
        self.assertEqual(headers["X-Restli-Protocol-Version"], "2.0.0")
        self.assertEqual(headers["Authorization"], "Bearer test-token-not-real")
        self.assertEqual(body["author"], "urn:li:person:abc123")
        self.assertEqual(body["lifecycleState"], "PUBLISHED")
        share = body["specificContent"]["com.linkedin.ugc.ShareContent"]
        self.assertEqual(share["shareCommentary"]["text"], GOOD)
        self.assertEqual(share["shareMediaCategory"], "NONE")
        self.assertEqual(body["visibility"], {"com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"})
        self.assertNotIn("Atomos", json.dumps(body))
        saved = path.read_text()
        self.assertIn("published: urn:li:share:7000000000000000001", saved)
        self.assertTrue(saved.rstrip().endswith(GOOD.splitlines()[-1]))

    def test_a_published_file_is_never_posted_twice(self):
        self.add("a.md")
        self.run_it(); self.run_it(); self.run_it(now=NOW + dt.timedelta(days=1))
        self.assertEqual(len(self.posts()), 1)

    def test_unapproved_posts_stay_put(self):
        for value in ("no", "", "maybe", "pending"):
            self.add(f"{value or 'blank'}.md", approved=value)
        self.assertEqual(self.run_it(), 0)
        self.assertEqual(self.posts(), [])

    def test_future_posts_wait(self):
        self.add("a.md", at="2027-01-05T18:00:00+05:30")
        self.run_it()
        self.assertEqual(self.posts(), [])
        self.assertTrue(self.lines[0].startswith("wait"))

    def test_time_zone_offset_is_respected(self):
        self.add("a.md", at="2027-01-05T09:31:00+05:30")   # one minute after NOW
        self.run_it()
        self.assertEqual(self.posts(), [])
        self.run_it(now=NOW + dt.timedelta(minutes=2))
        self.assertEqual(len(self.posts()), 1)

    def test_a_backlog_is_not_dumped_after_an_outage(self):
        self.add("old.md", at="2027-01-01T09:00:00+05:30")
        self.assertEqual(self.run_it(), 0)
        self.assertEqual(self.posts(), [])
        self.assertIn("hours late", self.lines[0])

    def test_one_post_a_day_by_default(self):
        self.add("a.md", at="2027-01-05T08:00:00+05:30")
        self.add("b.md", at="2027-01-05T09:00:00+05:30")
        self.run_it()
        self.assertEqual(len(self.posts()), 1)
        self.run_it(now=NOW + dt.timedelta(minutes=30))
        self.assertEqual(len(self.posts()), 1)
        self.run_it(now=NOW + dt.timedelta(hours=21))       # next UTC day, still within 24 hours of b
        self.assertEqual(len(self.posts()), 2)

    def test_heavy_text_is_held_back(self):
        self.add("a.md", text=HEAVY)
        self.assertEqual(self.run_it(), 0)
        self.assertEqual(self.posts(), [])
        self.assertIn("heavy", self.lines[0])
        self.run_it(allow_heavy=True)
        self.assertEqual(len(self.posts()), 1)

    def test_text_over_the_limit_is_an_error(self):
        self.add("a.md", text="A plain sentence about our work. " * 120)
        self.assertEqual(self.run_it(), 1)
        self.assertEqual(self.posts(), [])

    def test_broken_headers_are_errors_not_posts(self):
        (self.queue / "nohead.md").write_text(GOOD)
        self.add("nozone.md", at="2027-01-05T09:00:00")
        self.add("badvis.md", extra="visibility: EVERYONE\n")
        self.assertEqual(self.run_it(), 1)
        self.assertEqual(self.posts(), [])

    def test_a_refusal_from_linkedin_fails_the_run_and_leaves_the_file(self):
        path = self.add("a.md")
        FakeLinkedIn.status = 401
        self.assertEqual(self.run_it(), 1)
        self.assertIn("HTTP 401", self.lines[0])
        self.assertNotIn("published:", path.read_text())
        self.assertNotIn("test-token-not-real", "\n".join(self.lines))

    def test_missing_token_fails_without_calling_anyone(self):
        self.add("a.md")
        os.environ.pop("LINKEDIN_ACCESS_TOKEN")
        self.assertEqual(self.run_it(), 1)
        self.assertEqual(FakeLinkedIn.calls, [])
        os.environ["LINKEDIN_ACCESS_TOKEN"] = "x"

    def test_person_urn_can_be_given_and_connections_visibility_is_sent(self):
        os.environ["LINKEDIN_PERSON_URN"] = "urn:li:person:given"
        self.add("a.md", extra="visibility: connections\n")
        self.run_it()
        self.assertEqual([c[0] for c in FakeLinkedIn.calls], ["POST"])
        body = self.posts()[0][3]
        self.assertEqual(body["author"], "urn:li:person:given")
        self.assertEqual(body["visibility"]["com.linkedin.ugc.MemberNetworkVisibility"], "CONNECTIONS")

    def test_token_expiry_warning(self):
        os.environ["LINKEDIN_TOKEN_EXPIRES"] = "2027-01-09"
        self.run_it(live=False)
        self.assertTrue(any("expires in 4 days" in line for line in self.lines))

    def test_readme_in_the_queue_is_ignored(self):
        (self.queue / "README.md").write_text("# my queue")
        self.assertEqual(self.run_it(), 0)

    def test_the_default_api_is_linkedin(self):
        self.assertEqual(publish.API, "https://api.linkedin.com")


if __name__ == "__main__":
    unittest.main()
