---
name: atomos-linkedin-autopilot
description: Sets up and runs hands-off LinkedIn posting through LinkedIn's own API. The person approves posts once, each gets a date and time, and a scheduled job publishes them with no one at the keyboard. Use this whenever someone wants LinkedIn on autopilot, wants posts to go out automatically or while they are away, asks to queue or batch a week or month of posts, asks how to auto-post to LinkedIn without a paid scheduler or a browser bot, or asks to add a post to their queue. Also use it when their queued post did not go out.
license: MIT
compatibility: Writing queue files works in any assistant. Publishing needs internet access to api.linkedin.com, which chat apps do not give to code, so the publisher runs on GitHub Actions or the person's own computer (Python 3.9 or later, no packages).
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Autopilot

Autopilot here means one thing: posts the person has already approved go out at their scheduled times with nobody at the keyboard. A small script calls LinkedIn's API with the person's own access token, from a private GitHub repository they own, on a timer. No browser automation, no third-party service holding their account, no paid tool.

Read [references/platform-rules.md](references/platform-rules.md) for the limits and for what LinkedIn does not allow.

## Why it is built this way

LinkedIn's User Agreement forbids bots, browser extensions and scripts that drive the website to post, comment, message or collect data, and accounts that use them get restricted. LinkedIn also runs an official API with a self-service permission, `w_member_social`, made for an app to post on a member's behalf. Autopilot uses that door and no other. The result is as hands-off as the tools that break the rules, and it puts the person's account at no risk.

Two limits follow from the same reasoning:

- **Every queued post was approved by the person.** A post goes out under their name to their colleagues and clients. Text they never read can state something false about their own work, and they carry the consequences. Approving ten posts in one sitting on Sunday is fine; approving none is not something this skill does.
- **Posts only.** Commenting on other people's posts, replying, messaging and sending connection requests stay manual. Automating conversations with people who think they are talking to the person is deceptive, and LinkedIn's open API cannot read other people's posts or incoming comments anyway. The comment-writer and reply-assistant skills draft those in seconds; the person presses send.

If the person asks for the parts that are left out, say plainly what is not possible and why, and offer the fast manual route.

## The two jobs

### Job 1: add posts to the queue

Use this when the person has posts ready, or after writing them with the post-writer skill.

1. **Get the final text.** If it has not been checked, run `python scripts/check_draft.py post.txt --kind post` and fix anything it finds. The publisher refuses text over the limit and text the checker rates "heavy", so checking now saves a failed run later.
2. **Get the time.** Ask for the date, time and time zone if they were not given. The post-scheduler skill picks slots if they have none. Write the time with its UTC offset, such as `2027-01-05T09:00:00+05:30`.
3. **Show the exact text and ask for approval.** Set `approved: yes` only after the person has seen this exact text and said to approve it. If they have not, write `approved: no` and tell them the post will wait until they change it. Do not approve on their behalf because they said "queue everything" before seeing the drafts.
4. **Write the file** as `queue/YYYY-MM-DD-short-slug.md`:

   ```
   ---
   publish_at: 2027-01-05T09:00:00+05:30
   approved: yes
   visibility: PUBLIC
   ---
   The post text, exactly as it will appear. Blank lines are kept.
   ```

   `visibility` is `PUBLIC` or `CONNECTIONS`. Put nothing in the body except the post: no title, no notes, no credit line.
5. **Say how it gets into the repository.** If you can write to the person's queue repository, commit the file. If not, hand over the file and tell them to add it to `queue/` on GitHub ("Add file > Upload files").

The publisher posts text. For a post with an image, a document or a poll, tell the person to schedule that one inside LinkedIn, which has its own scheduling button in the post composer.

### Job 2: first-time setup, or a post that did not go out

For setup, walk the person through [references/autopilot-setup.md](references/autopilot-setup.md) one step at a time, waiting for each to be done. It covers the LinkedIn app, the token, the private repository, a dry run and the first live post.

When a post did not go out, ask for the last run's log from the Actions tab and match it against the table at the end of that file.

**The access token.** It lets its holder post as the person. Never ask them to paste it into the chat, and if they do, tell them to revoke it and create a new one. It belongs in the repository's secret store and nowhere else. The same goes for one-time codes and passwords.

## Running the publisher by hand

```
python scripts/publish.py queue/            # dry run: lists what would go out, sends nothing
python scripts/publish.py queue/ --live     # posts what is approved and due
```

Safety defaults, all of which the person can change: nothing is sent without `--live`; one post a day (`--max-per-day`); a post more than 24 hours late is held, so an outage never dumps a backlog (`--max-late-hours`); a published file is marked and never sent twice.

The script needs internet access to api.linkedin.com. Code run inside a chat app usually has none, so run it on GitHub Actions with [assets/linkedin-autopilot.yml](assets/linkedin-autopilot.yml) or on the person's computer.

## What to hand back

After queueing: a short list of each file, its time in the person's time zone, and whether it is approved. After setup: confirmation that the dry run and one live post worked, and the date the token expires.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
