<p align="center"><a href="https://atomostechnologies-com.github.io/linkedin-skills/"><img src="docs/assets/social-card.png" alt="Atomos LinkedIn Skills: twelve LinkedIn skills for Claude, ChatGPT, Gemini and DeepSeek, by Atomos Technologies" width="720"></a></p>

# Atomos LinkedIn Skills

Twelve free, open-source skills for LinkedIn, made by [Atomos Technologies](https://atomostechnologies.com). They work in **Claude**, **ChatGPT**, **Gemini**, **DeepSeek** and any agent that reads `SKILL.md` folders.

They write, check and plan in your voice. Autopilot then publishes the posts you approved, through LinkedIn's own API.

**[Download and try the draft checker](https://atomostechnologies-com.github.io/linkedin-skills/)**

## What is different about this pack

- **One source, every assistant.** Each skill ships as a standard skill ZIP (Claude, ChatGPT), a Gemini-layout ZIP, and a single Markdown file you can attach to any chat, DeepSeek included.
- **Autopilot through the front door.** Approved posts publish themselves from a private GitHub repository you own, using LinkedIn's official API and your own token. No browser bot, no paid scheduler, no service in the middle holding your account.
- **A checker that is code.** One rules file drives a Python script inside the skills and a [page in your browser](https://atomostechnologies-com.github.io/linkedin-skills/#check), so "does this read like AI?" gets the same answer everywhere.
- **Nothing invented.** The skills ask for the facts only you have, or leave a marked gap. They never make up a client, a number or a story.
- **Tested.** 49 tests cover the checker, the browser port, the schedule maths, the publisher and every download. They run on each change.

## The skills

| | Skill | What it does |
| --- | --- | --- |
| Write | `atomos-linkedin-post-writer` | A post from your notes, in your voice, with an opening that works before "see more" |
| | `atomos-linkedin-hook-generator` | Eight honest openings for a draft, ranked with reasons |
| Check | `atomos-linkedin-humanizer` | Rewrites AI-sounding text and asks for the details it is missing |
| | `atomos-linkedin-ai-tell-checker` | Shows what gives a draft away as machine-written, line by line |
| | `atomos-linkedin-post-reviewer` | An editor's review before you publish, and a read of your past numbers |
| Publish | `atomos-linkedin-autopilot` | Publishes approved posts at their times through LinkedIn's API |
| | `atomos-linkedin-post-scheduler` | Posting slots for your audience, converted across time zones |
| Talk | `atomos-linkedin-comment-writer` | Comments on other people's posts that add something |
| | `atomos-linkedin-reply-assistant` | Replies to the comments on your own post, questions and buyers first |
| Plan | `atomos-linkedin-content-planner` | Pillars, a four-week calendar and an idea bank from your own work |
| Be found | `atomos-linkedin-profile-optimizer` | Headline, About and Experience for the visitor you want |
| | `atomos-linkedin-engagement-finder` | Who is worth your time, and searches to run yourself |

## Install

Pick your assistant on [the download page](https://atomostechnologies-com.github.io/linkedin-skills/#skills) and it hands you the right files and steps. In short:

| Assistant | File | Where it goes |
| --- | --- | --- |
| Claude app | `downloads/<skill>.zip` or the plugin ZIP | Plugins > Add > Upload plugin (or Customize > Skills > + > Upload a skill) |
| Claude Code | | `claude plugin marketplace add atomostechnologies-com/linkedin-skills` then `claude plugin install linkedin-skills@atomos-technologies` |
| ChatGPT with Skills | `downloads/<skill>.zip` | Plugins > Skills > add > Upload from your computer. Listed by OpenAI for Business, Enterprise, Healthcare and Edu workspaces |
| Gemini | `downloads/gemini/<skill>.zip` | gemini.google.com > Skills > Create > Upload, one skill per upload |
| DeepSeek app or website | `downloads/one-file/<skill>.md`, or the all-in-one file | Attach it to a chat with your request. We found no skills upload in the chat |
| DeepSeek Harness | | `npx skills add atomostechnologies-com/linkedin-skills` in your project folder, then `npx @deepseek-ai/dsh web`. Needs Node.js 24.22 or later. Loaded and opened by release 0.3.0-rc.4 in our test |
| Any assistant | `downloads/one-file/<skill>.md`, or all twelve in `atomos-linkedin-skills-all-in-one.md` | Attach to a chat, or add to a project's files |
| Coding agents | | `npx skills add atomostechnologies-com/linkedin-skills`, or copy folders from `skills/` |

Platform steps were checked on 25 December 2026. Menus move; the product's own help page wins when they differ.

## Autopilot in one minute

1. You approve posts and give each a time. Each is a small Markdown file:

   ```
   ---
   publish_at: 2027-01-05T09:00:00+05:30
   approved: yes
   ---
   The post text, exactly as it will appear.
   ```

2. The files live in `queue/` in a private repository of yours, next to a scheduled GitHub Actions job.
3. The job runs twice an hour and posts whatever is approved and due, through `POST https://api.linkedin.com/v2/ugcPosts` with your token, which is stored as a repository secret.

Safety defaults: nothing goes out unapproved, one post a day, text the checker rates "heavy" is held back, nothing is sent twice, and a backlog waits for you after an outage. Setup takes about 20 minutes: [autopilot-setup.md](skills/atomos-linkedin-autopilot/references/autopilot-setup.md).

What autopilot does not do, on purpose: comment, reply, message or send connection requests. LinkedIn's rules forbid bots that do, and people who get a reply expect a person wrote it. The comment and reply skills draft those in seconds, and you send them.

LinkedIn tokens last 60 days, so the token is renewed by hand every two months. The publisher's logic is covered by tests against a local stand-in for the API. Run the dry run and one live post from the setup guide before relying on it.

## The draft checker

```
python shared/scripts/check_draft.py draft.txt --kind post
```

It reports length against LinkedIn's limit, where the "see more" cut falls, and counts stock words, stock phrases and sentence shapes that readers have learned to spot. The score is tell points per 100 words: under 1.5 is clean, 4 or more is heavy. It is not an AI detector, and nothing can tell you what a detector will say.

## Develop

```
python scripts/build.py          # copy shared files into skills, validate, build every download
python -m unittest discover -s tests
```

`shared/` is the single source for references and scripts used by more than one skill. `scripts/build.py` copies them into each skill, checks every skill against the rules common to the Agent Skills specification and the Claude, ChatGPT and Gemini uploaders, and writes the four editions into `docs/downloads/`. CI fails if anything is stale.

## Made by Atomos Technologies

[Atomos Technologies](https://atomostechnologies.com) is a software and AI engineering company in Kolkata, India. If you want a tool like this built around your own business, write to care@atomostechnologies.com.

MIT licence. An independent project, not affiliated with, endorsed by or sponsored by LinkedIn, Anthropic, OpenAI, Google or DeepSeek. LinkedIn, Claude, ChatGPT, Gemini and DeepSeek are trademarks of their owners.
