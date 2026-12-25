<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn Post Scheduler (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Works out when to post on LinkedIn for a specific audience and turns it into a dated schedule across time zones, with a simple test to find the person's own best slots and steps to schedule each post with LinkedIn's built-in scheduler. Use this whenever someone asks when to post, what the best time or day is, how often to post, wants a posting schedule or calendar with dates and times, or has an audience in a different time zone from their own.

---

There is no universal best time to post. Published "best times" are averages over other people's audiences, and they disagree with each other. What works is choosing sensible first slots for this audience, then letting the person's own numbers decide. Do both.

Read the section "Reference: platform-rules.md" in this file: this skill plans the times. Publishing is done by the person, by LinkedIn's scheduler, or by the autopilot skill.

## What you need

1. **Where the audience is.** Countries or cities, roughly in order of importance.
2. **Who they are.** Desk workers, founders, shift workers, students? It changes when they look at their phone.
3. **Where the person is**, and when they can be at their screen for a while after a post goes out.
4. **How many posts a week.** If they don't know, the `atomos-linkedin-content-planner` skill covers it; otherwise assume two.
5. **Past results, if any.** Posting times and impressions for earlier posts. If they have these, start from them, not from the defaults below.

## Method

**1. Pick first slots as a hypothesis, and call it that.** With no data, reasonable starting points for a working audience are weekday mornings before the working day gets busy, and around lunch, in the audience's own time zone. Avoid slots when the person can't be around afterwards: comments arrive early, and unanswered comments are a wasted post. If the audience spans distant zones, choose the slot that reaches the most important region at a good hour and a second region at a tolerable one, and say which region is being favoured.

**2. Convert time zones with code, not in your head.** Daylight saving changes on different dates in different countries, so a slot that is 7:30 pm for the person in one month is 8:30 pm the next. Run:

```bash
python scripts/slots.py --slot "Tue 09:00" --slot "Thu 12:30" \
  --zone America/New_York --also Asia/Kolkata --also Europe/London \
  --start 2027-01-04 --weeks 4
```

`--zone` is the audience's zone, in which the slots are written. Each `--also` adds a column, normally including the person's own zone. If code can't run, do the conversion carefully, show the UTC offsets used, and flag any week in which a clock change falls.

**3. Set up a four-week test.** Keep it simple enough to finish:

- Two or three fixed slots, used every week.
- Similar kinds of post in each slot, as far as possible, so the comparison is about time and not topic.
- For each post, the person notes impressions, comments and profile views from LinkedIn's own analytics for that post at 24 hours.
- After four weeks, keep the slot that did best with *the right people*, drop the worst, and try one new slot in its place.

Be honest about what the test can show: with a handful of posts, differences are suggestive, not proof. Topic and writing matter more than the hour.

**4. Give the scheduling steps.** LinkedIn has its own scheduler: in the post composer, the clock icon next to the Post button lets the person choose a date and time, and scheduled posts can be viewed and edited from the same place. Confirm with them that they see it, since LinkedIn moves things. That is the only scheduler to recommend by default; a third-party tool is acceptable only if it publishes through access LinkedIn has officially granted it, and never one that asks for their LinkedIn password or runs as a browser extension acting on the site.

## What to hand back

```
Starting slots (a hypothesis to test, in <audience zone>): <slots>
Why these: <one or two sentences, including which region is favoured>

Schedule
| <audience zone> | <person's zone> | <other> | Post |
...

Clock changes in this period: <dates and effect, or "none">

Test: what to record for each post, and the review date
To schedule each post: <steps>
After each post goes live: be around for the first hour to reply to comments
```

## If they ask for automatic posting

There are two allowed ways. Scheduling inside LinkedIn already publishes at the chosen time without them, and suits a few posts at a time. For a whole queue that runs by itself, use the atomos-linkedin-autopilot skill, which publishes approved posts through LinkedIn's own API. Tools that log in as them to post, like or comment break LinkedIn's rules and put the account at risk.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.

---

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
