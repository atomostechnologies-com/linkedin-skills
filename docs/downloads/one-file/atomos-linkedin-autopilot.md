<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn Autopilot (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Sets up and runs hands-off LinkedIn posting through LinkedIn's own API. The person approves posts once, each gets a date and time, and a scheduled job publishes them with no one at the keyboard. Use this whenever someone wants LinkedIn on autopilot, wants posts to go out automatically or while they are away, asks to queue or batch a week or month of posts, asks how to auto-post to LinkedIn without a paid scheduler or a browser bot, or asks to add a post to their queue. Also use it when their queued post did not go out.

---

Autopilot here means one thing: posts the person has already approved go out at their scheduled times with nobody at the keyboard. A small script calls LinkedIn's API with the person's own access token, from a private GitHub repository they own, on a timer. No browser automation, no third-party service holding their account, no paid tool.

Read the section "Reference: platform-rules.md" in this file for the limits and for what LinkedIn does not allow.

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

For setup, walk the person through the section "Reference: autopilot-setup.md" in this file one step at a time, waiting for each to be done. It covers the LinkedIn app, the token, the private repository, a dry run and the first live post.

When a post did not go out, ask for the last run's log from the Actions tab and match it against the table at the end of that file.

**The access token.** It lets its holder post as the person. Never ask them to paste it into the chat, and if they do, tell them to revoke it and create a new one. It belongs in the repository's secret store and nowhere else. The same goes for one-time codes and passwords.

## Running the publisher by hand

```
python scripts/publish.py queue/            # dry run: lists what would go out, sends nothing
python scripts/publish.py queue/ --live     # posts what is approved and due
```

Safety defaults, all of which the person can change: nothing is sent without `--live`; one post a day (`--max-per-day`); a post more than 24 hours late is held, so an outage never dumps a backlog (`--max-late-hours`); a published file is marked and never sent twice.

The script needs internet access to api.linkedin.com. Code run inside a chat app usually has none, so run it on GitHub Actions with [assets/linkedin-autopilot.yml](https://github.com/atomostechnologies-com/linkedin-skills/blob/main/skills/atomos-linkedin-autopilot/assets/linkedin-autopilot.yml) or on the person's computer.

## What to hand back

After queueing: a short list of each file, its time in the person's time zone, and whether it is approved. After setup: confirmation that the dry run and one live post worked, and the date the token expires.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.

---

# Reference: autopilot-setup.md

One-time setup, about 20 minutes. After it, a post file with `approved: yes` goes out by itself at its `publish_at` time.

The steps on LinkedIn's side follow LinkedIn's developer documentation as read on 25 December 2026. Menu names in the Developer Portal can change; go by the product and permission names.

### Contents

1. What you need
2. Create the LinkedIn app
3. Create the access token
4. Create the private repository
5. Dry run, then go live
6. Every 60 days: renew the token
7. If something goes wrong

### 1. What you need

- A LinkedIn account, and a LinkedIn company page to attach the app to. LinkedIn asks for a page when you create an app.
- A GitHub account. A private repository and the scheduled runs used here fit in GitHub's free allowance.

### 2. Create the LinkedIn app

1. Open https://www.linkedin.com/developers/apps and create an app. Give it your own name and attach your company page.
2. On the app's **Products** tab, add **Share on LinkedIn** (this grants the permission `w_member_social`, which lets the app create posts for you) and **Sign In with LinkedIn using OpenID Connect** (permissions `openid` and `profile`, used once per run to read your member id).

Both products are open to every developer; neither needs LinkedIn's approval.

### 3. Create the access token

1. Open LinkedIn's token generator: https://www.linkedin.com/developers/tools/oauth/token-generator
2. Choose your app, tick `openid`, `profile` and `w_member_social`, and approve the request as yourself.
3. Copy the token. Note the expiry date shown on the page.

The token lets its holder post as you. Treat it like a password: never paste it into a chat with an assistant, a file in the repository, or an issue. It goes in one place only, the repository secret in the next step.

### 4. Create the private repository

1. Create a new **private** repository on GitHub, for example `linkedin-queue`.
2. Add these files from the skill:

   ```
   .github/workflows/linkedin-autopilot.yml   <- assets/linkedin-autopilot.yml
   autopilot/publish.py                       <- scripts/publish.py
   autopilot/check_draft.py                   <- scripts/check_draft.py
   autopilot/tells.json                       <- scripts/tells.json
   queue/                                     <- your post files go here
   ```

3. In the repository, open **Settings > Secrets and variables > Actions**.
   - Under **Secrets**, add `LINKEDIN_ACCESS_TOKEN` with the token.
   - Under **Variables**, add `LINKEDIN_TOKEN_EXPIRES` with the expiry date, written like `2027-03-01`. The run warns you in its log during the last seven days.

### 5. Dry run, then go live

1. Add one queue file with `approved: yes` and a `publish_at` a few minutes in the past.
2. Open the **Actions** tab, choose **LinkedIn autopilot**, and press **Run workflow** with "Really post?" set to **no**. The log should say `would post  <file>`.
3. Run it again with **yes**. The log says `posted`, the post appears on your profile, and the file gains a `published:` line.

From then on the schedule runs twice an hour. GitHub can start a scheduled run several minutes late, so treat `publish_at` as "not before", not as an exact minute.

### 6. Every 60 days: renew the token

LinkedIn issues access tokens that last 60 days, and renewing them automatically is open only to LinkedIn's approved partners. So every two months: repeat step 3, then update the secret and the expiry variable. If you forget, nothing is lost: posts stay in the queue, the run fails with "the token may have expired", and files more than 24 hours late wait for a new `publish_at`.

### 7. If something goes wrong

| The log says | What it means | What to do |
| --- | --- | --- |
| `skip ... not approved` | The file has no `approved: yes` | Read the post, then set it |
| `skip ... draft checker rates it heavy` | The text is full of stock AI phrasing | Rewrite it with the humanizer skill |
| `skip ... hours late` | The run was down when it was due | Set a new `publish_at` |
| `wait ... daily limit` | One post a day by default | It goes out the next day, or raise `--max-per-day` in the workflow |
| `FAILED ... HTTP 401` | Token expired or revoked | Step 6 |
| `FAILED ... HTTP 403` | The token lacks `w_member_social` | Add the product in step 2 and create a new token |
| `FAILED ... HTTP 422` or `400` | LinkedIn refused the text | Read the message; a duplicate of a recent post is a common cause |

To stop everything at once: Actions tab > LinkedIn autopilot > "..." > Disable workflow. To cut the app off from your account: LinkedIn > Settings > Data privacy > Permitted services.

# Reference: platform-rules.md

Checked 25 December 2026. LinkedIn changes these without notice, so when a number matters, trust the live counter in LinkedIn's own editor over this file.

### Length limits

| Field | Limit | How sure |
| --- | --- | --- |
| Post | 3,000 characters | Stated on LinkedIn Help |
| Comment or reply | 1,250 characters | Stated on LinkedIn Help for groups; the editor enforces it elsewhere |
| Headline | 220 characters | Enforced by the editor; LinkedIn Help gives no number |
| About | 2,600 characters | Enforced by the editor; LinkedIn Help gives no number |

Emoji and some symbols count as two characters.

### The fold

The feed shows only the start of a post, then "see more". Third-party measurements put the cut at about 210 characters on desktop and about 140 on a phone, and it moves with line breaks and screen size. LinkedIn publishes no figure. Work to the smaller number: the first 140 characters have to make sense, and earn the tap, without anything that follows.

### Who presses the buttons

LinkedIn's User Agreement and its Help page "Prohibited software and extensions" do not allow bots, browser extensions, scrapers or other automated tools that act on the site without LinkedIn's authorisation. An AI model clicking through the site for someone is one of those. That covers posting, commenting, liking, messaging, sending connection requests and copying other members' data. LinkedIn says accounts that use such tools can be restricted or shut down.

There is one authorised way to post without pressing the button: LinkedIn's own API. Its self-service permission `w_member_social` exists so that an app the member has approved can post for them. The autopilot skill uses it to publish posts the person has already approved, at the times they chose.

So the line these skills hold is this:

- The assistant writes, checks and plans. The person reads every post and approves it before it can go out.
- Publishing happens in one of three ways: the person posts it, LinkedIn's own scheduler posts it (the clock in the post composer), or the autopilot skill posts it through LinkedIn's API.
- Comments, replies, messages and connection requests are always sent by the person. The skills draft them.
- Do not drive linkedin.com with a browser agent or a script, even if one is available in the session, and do not collect other members' profile data in bulk. If the person asks for that, explain the account risk and offer the allowed route instead.
- Work from what the person gives you: text they paste, screenshots, their own analytics, and the data export LinkedIn provides for their own account.
- Engagement pods and copy-paste comments count as inauthentic engagement under the same rules. One considered comment beats twenty generic ones, and it is the only kind worth writing.

### Honesty

- Never invent facts about the person: clients, numbers, job titles, results, quotes, stories. Ask, or leave a clearly marked gap such as [your number here].
- Never promise reach, followers, leads or that a text will pass an AI detector. Nobody can promise those.
- If the person's employer or client has rules on confidentiality or on disclosing AI help, those rules still apply to anything written here.
