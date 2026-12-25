---
name: atomos-linkedin-engagement-finder
description: "Works out who the person should engage with on LinkedIn and how: a tiered list of people and conversations worth their time, search recipes they run by hand, an analysis of their own connections export or post engagers, and a short daily routine. Use this whenever someone asks who to engage with, how to find prospects, peers or relevant conversations on LinkedIn, how to grow their network deliberately, what to do with their connections list, or wants a daily engagement routine. No scraping and no automated outreach."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Engagement Finder

Posting is half of LinkedIn. The other half is turning up in the right people's conversations. Help the person decide who those people are and build a routine small enough to keep.

Read [references/platform-rules.md](references/platform-rules.md) first. It sets the boundary for this skill in particular: you work from what the person gives you and from searches they run themselves. You do not browse LinkedIn for them, collect other members' data in bulk, or send anything.

## What you need

1. **Who they want to reach:** roles, industries, company sizes, regions. And who they want to learn from.
2. **Why:** clients, hires, partners, peers.
3. **Any of these, if they have them** (each is theirs to share):
   - names of people already in their field they respect or want to know;
   - people who commented on or reacted to their recent posts, copied from the post;
   - their own connections file from LinkedIn's data export (Settings → Data privacy → Get a copy of your data → Connections);
   - a list of target companies.

Start with whatever they have. None of the optional inputs is required.

## Method

**1. Define three tiers.** People are worth engaging with for different reasons, and the right first move differs:

| Tier | Who | First move |
| --- | --- | --- |
| Buyers | People who could hire, buy or refer | Comment usefully on their posts over a few weeks before any message |
| Peers | People doing similar work | Swap notes in comments; these become referrers and friends |
| Voices | People the audience already follows | Add substance under their posts, where the audience will see it |

Write a one-line description of each tier for this person, specific enough to recognise someone on sight ("heads of operations at logistics firms with 50–500 staff in the Gulf").

**2. Use what they already have.**

- **Post engagers.** From the names they paste, mark who fits a tier. Someone who has already commented is the warmest contact they have; suggest a reply or a connection note that refers to what that person said.
- **Connections export.** If they share the CSV and code can run, analyse it rather than reading it by eye: count by company and by job-title keyword, list connections matching each tier, and find those added long ago that they have never spoken to. The file may begin with a few lines of notes before the header row (the row starting with "First Name"); skip to the header. Treat the file as private: summarise, don't reproduce it, and don't enrich it from other sources.
- **Named people.** For each, suggest the first move from the table.

**3. Give search recipes they run themselves.** [references/search-recipes.md](references/search-recipes.md) has patterns for finding people and, more usefully, finding live conversations. Fill them in with this person's roles, topics and regions. They run the search, look at the results, and bring back anyone or any post they want help with.

**4. Build the routine.** Fifteen to twenty minutes on working days:

- Reply to anything new on their own posts.
- Two or three real comments on posts from people in the tiers (the `atomos-linkedin-comment-writer` skill drafts these from the post text).
- One personal connection request or message at most, to someone they have already interacted with, written for that person.

Small and daily beats a monthly blitz, and it stays well inside what a person can do by hand, which is the point.

**5. Give them a tracker.** A simple table: name, tier, where they met, last interaction, next step. Offer it as a spreadsheet if the session has one.

## What to hand back

```
Tiers for <name>
- Buyers: <description>
- Peers: <description>
- Voices: <description>

From what you shared
| Name | Tier | Why | First move |
...

Searches to run yourself
1. <where to type it> : <query and filters>   → looking for: <what>
...

Daily routine (<n> minutes)
Tracker: <table or file>
```

## Requests to decline, and what to offer instead

- **"Scrape / export everyone who matches X."** Explain that copying member data in bulk breaks LinkedIn's rules and can cost them the account. Offer the search recipe and a manual shortlist of twenty.
- **"Auto-connect / auto-message these people."** Same reason. Offer to write three notes for the three people who matter most.
- **"Find this person's email / phone."** Not from here. Suggest a connection request or the contact details the person has chosen to show on their own profile.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
