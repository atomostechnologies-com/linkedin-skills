<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn Engagement Finder (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Works out who the person should engage with on LinkedIn and how: a tiered list of people and conversations worth their time, search recipes they run by hand, an analysis of their own connections export or post engagers, and a short daily routine. Use this whenever someone asks who to engage with, how to find prospects, peers or relevant conversations on LinkedIn, how to grow their network deliberately, what to do with their connections list, or wants a daily engagement routine. No scraping and no automated outreach.

---

Posting is half of LinkedIn. The other half is turning up in the right people's conversations. Help the person decide who those people are and build a routine small enough to keep.

Read the section "Reference: platform-rules.md" in this file first. It sets the boundary for this skill in particular: you work from what the person gives you and from searches they run themselves. You do not browse LinkedIn for them, collect other members' data in bulk, or send anything.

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

**3. Give search recipes they run themselves.** the section "Reference: search-recipes.md" in this file has patterns for finding people and, more usefully, finding live conversations. Fill them in with this person's roles, topics and regions. They run the search, look at the results, and bring back anyone or any post they want help with.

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

# Reference: search-recipes.md

Patterns for LinkedIn's own search, to be filled in and run by the person. Filter names move around; use what the screen shows. Checked 25 December 2026.

### Finding conversations (start here)

Conversations matter more than profiles: a post from the right person, today, with a few comments, is an open door.

1. **Topic, this week.** Search a phrase the audience would use → choose **Posts** → set **Date posted** to *Past week* or *Past 24 hours* → sort by latest.
   Look for: posts from people in the tiers with real discussion underneath and fewer than a few dozen comments, where a new comment will still be seen.

2. **Their words, not ours.** Search the problem as the audience describes it ("can't find a technical co-founder", "our ERP is too slow"), in quotes for the exact phrase.
   Look for: people describing the problem the person solves.

3. **People already in the network.** Same search, with **From** or **Posted by** set to *1st connections* or *People you follow*.
   Look for: warm contacts to re-engage.

4. **A company.** Search the company name → **Posts** → **From organisation** if offered, or visit the company page's Posts tab.
   Look for: who at the company posts, and what they care about.

### Finding people

1. **Role and place.** Search a job title → **People** → filter by **Locations**, **Industry**, **Current company**.
2. **Boolean keywords.** LinkedIn's people search accepts `AND`, `OR`, `NOT` (in capitals), quotes for exact phrases, and brackets:
   `("head of operations" OR "operations director") AND (logistics OR freight) NOT recruiter`
3. **Second-degree first.** Filter **Connections** to *2nd*: there is someone in common, which is a reason to say hello.
4. **Who is active.** A profile that hasn't posted or commented in a year won't see a comment. Check the Activity section before adding someone to the list.

### Keeping up without searching every day

- **Bell on a profile.** On the profile of someone in the Voices or Buyers tier, the bell icon turns on notifications for their posts.
- **Follow, don't connect, at first.** Following puts their posts in the feed without a request they have to answer.
- **Saved searches and alerts**, where the person's plan offers them.
- **Own notifications.** People who viewed the profile, reacted or commented are already raising a hand.

### What these recipes are not

They are things a person types and reads. They are not a specification for a scraper or a browser agent, and results should not be copied out of LinkedIn in bulk. A shortlist of twenty names the person has actually looked at is worth more than two thousand rows.
