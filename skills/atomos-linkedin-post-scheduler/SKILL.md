---
name: atomos-linkedin-post-scheduler
description: "Works out when to post on LinkedIn for a specific audience and turns it into a dated schedule across time zones, with a simple test to find the person's own best slots and steps to schedule each post with LinkedIn's built-in scheduler. Use this whenever someone asks when to post, what the best time or day is, how often to post, wants a posting schedule or calendar with dates and times, or has an audience in a different time zone from their own."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Post Scheduler

There is no universal best time to post. Published "best times" are averages over other people's audiences, and they disagree with each other. What works is choosing sensible first slots for this audience, then letting the person's own numbers decide. Do both.

Read [references/platform-rules.md](references/platform-rules.md): this skill plans the times. Publishing is done by the person, by LinkedIn's scheduler, or by the autopilot skill.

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
