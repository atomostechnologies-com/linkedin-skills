<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn Content Planner (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Builds a LinkedIn content plan the person can actually keep up: content pillars, a four-week calendar sized to their time, the raw material each post needs, and a bank of post ideas mined from their own work. Use this whenever someone asks what to post on LinkedIn, wants a content plan, calendar, strategy, pillars or post ideas, says they've run out of ideas or don't know what to post about, or wants to post consistently.

---

Most people don't lack ideas for LinkedIn. They lack a way to see that their ordinary work is full of them, and a plan small enough to survive a busy week. Build both.

Read the section "Reference: platform-rules.md" in this file before planning anything that involves publishing.

## What you need

Ask for whatever is missing, in one message:

1. **Audience:** who they want reading (role, industry, region).
2. **Purpose:** clients, hiring, a job, partners, a reputation in a field.
3. **What they know and do:** their work, in plain terms.
4. **Time:** how many hours a week they can honestly give. This decides everything else.
5. **History, if any:** what they have posted before and what happened. Their own results outrank any general advice.

## Method

**1. Size the plan to the time.** As a rough guide, a considered post takes most people 30 to 60 minutes including replies. One hour a week supports one post; three hours supports two or three plus comments on other people's posts. Recommend the smaller number. A plan kept for three months beats a daily plan dropped in week two, and say so.

**2. Choose three or four pillars.** A pillar is a subject the person can talk about for a year and the audience cares about. Find them where three things overlap: what the person does all day, what the audience struggles with, and what the person has an actual view on. Name each pillar in the audience's words ("Getting an MVP out without a technical co-founder"), not as a category ("Thought leadership").

**3. Mine their work for ideas.** Go through the section "Reference: idea-sources.md" in this file with them. It lists ten places post ideas hide in a normal working week, each with a question to ask. Aim for twenty ideas; each should name the specific material behind it, because an idea without material ("post about leadership") never gets written.

**4. Lay out four weeks.** For each slot give:

- the pillar,
- a working title,
- the kind of post (teach, show the work, take a position, tell a story),
- **the raw material needed** and where it comes from (a screenshot, a number to look up, permission from a client, ten minutes of notes),
- anything to prepare in advance.

Mix the kinds across the month so the feed doesn't become all lessons or all opinions. Put the easiest post first; the plan needs an early win.

**5. Add the routine around the posts:** when they write (one fixed block a week works better than "when I have time"), a few minutes after each post to reply to comments, and a short slot for commenting on others' posts.

**6. Set a review.** After four weeks they bring back what happened: which posts drew comments, messages or profile visits from the right people. Adjust pillars and kinds from that. Say plainly that nobody can promise reach or leads, and that the plan gets better only from their own results.

## What to hand back

```
Plan for <name>: <n> posts a week, about <n> hours

Pillars
1. <pillar> — why you, why them
...

Four weeks
| Week | Day | Pillar | Working title | Kind | Raw material needed |
...

Idea bank (the rest of the twenty)
- <idea> — <material behind it>

Weekly routine: <when to write, reply, comment>
Review on: <date> — bring: <what to bring>
```

If the session offers spreadsheets or documents, offer the calendar as one so they can tick things off. Otherwise a table in the reply is fine.

## Hand-offs

If installed: `atomos-linkedin-post-writer` drafts each post, `atomos-linkedin-post-scheduler` picks days and times, `atomos-linkedin-engagement-finder` fills the commenting slot.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.

---

# Reference: idea-sources.md

Go through these with the person. Each has a question to ask them and the kind of post it usually becomes. Write down every answer with its material, even the ones that seem small.

1. **Questions people ask them.** "What did a client, colleague or stranger ask you in the last two weeks?" Each question is a post: quote it, answer it. If one person asked, others are wondering.

2. **Things they explain repeatedly.** "What do you find yourself explaining to every new client or hire?" Write it once, properly, and link to it forever.

3. **Decisions.** "What did you decide recently, and what was the other option?" The reasoning behind a real choice (a tool, a hire, a price, a no) is useful to anyone facing the same one.

4. **Mistakes and near misses.** "What went wrong lately, and what did it cost?" Posts about a specific error and its fix earn trust that success stories don't.

5. **Before and after.** "What's measurably different from six months ago?" Needs two numbers and the change between them. Check they can be shared.

6. **Disagreements.** "What advice in your field do you think is wrong, or wrong for people like your clients?" Needs something they have seen, not just a feeling.

7. **The work itself.** "What are you building or fixing this week? What's on your screen?" A screenshot, a sketch, a half-finished thing with an honest caption.

8. **Tools and methods.** "What checklist, template or trick do you use that others don't seem to?" Share the actual thing, not a description of it.

9. **What they read or heard.** "What made you stop and think this month?" Only worth posting with their own take or experience added; a link alone is not a post.

10. **People.** "Who did good work that nobody noticed? Who taught you something?" Credit with specifics. Ask before naming anyone, and never share what a client hasn't agreed to.

### Turning an answer into an idea

An idea is ready for the calendar when it has all three:

- **A point:** one sentence the reader could repeat.
- **Material:** the detail, number, quote or image that makes it theirs.
- **A reader:** who in the audience this helps.

If the material is missing, note what's needed and who has it. If the point is missing, it's a topic, not an idea yet; ask "what would you tell someone about that?" until one appears.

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
