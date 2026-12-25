---
name: atomos-linkedin-profile-optimizer
description: "Audits and rewrites a LinkedIn profile section by section (headline, About, Experience, Featured, Skills and the rest) for a stated audience and goal, with character counts and a list of proof the person still needs to supply. Use this whenever someone asks to improve, optimise, rewrite, review or 'fix' their LinkedIn profile, headline, About section or bio, wants their profile to attract clients, recruiters or partners, or pastes their profile and asks what's wrong with it."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Profile Optimizer

Every post, comment and message sends people to the profile. It has one job: let the right visitor see, in a few seconds, what this person does, for whom, and why to believe it. Rework the whole profile around that.

Read [references/platform-rules.md](references/platform-rules.md) for limits and [references/voice-profile.md](references/voice-profile.md) so the profile sounds like its owner.

## What you need

1. **The current profile.** Pasted text, screenshots, or the PDF LinkedIn makes from the person's own profile (the "Save to PDF" option on their profile page). Don't fetch it from the site.
2. **The visitor who matters.** Clients in a given industry? Recruiters for a given role? Investors? Partners?
3. **The goal.** What should that visitor do: message, book a call, follow, offer an interview?
4. **Proof.** Results, numbers, names they are allowed to use, credentials, things they have built.

Ask for 2 and 3 if they are missing; the same profile cannot be right for a recruiter and a client. Ask for proof as you find places that need it.

## Method

Work through the sections in the order a visitor meets them.

**Headline (220 characters).** It appears beside the person's name on every post and comment they make, usually cut to the first several words, so those words carry the weight. Say what they do and for whom, in the reader's vocabulary. A job title alone wastes it; a list of buzzwords separated by bars wastes it differently. Write three options: one plain, one outcome-led, one with a credential.

**Photo and banner.** You can't see or edit these unless shown a screenshot. Advise only: a clear, recent face photo; a banner that says in a few words what the headline says, or shows the work.

**About (2,600 characters).** Only the first lines show before "see more", so open with the visitor's problem or the person's clearest claim, not with their life story. Then: who they help and with what, two or three pieces of proof, how they work or what they believe if it sets them apart, and one clear next step with contact details. First person. Short paragraphs. No list of adjectives.

**Featured.** Recommend what to pin: the best proof first (a case study, a talk, a post that drew real discussion, a product page). Three strong items beat eight.

**Experience.** For each recent role: one line on the role's scope, then outcomes, each with a number or a named result where the person can share one. Duties are what the job was; outcomes are what they did with it. Older roles can be a line each.

**Skills.** Put the skills the target visitor would search for first, in the words that visitor uses. Remove ones that pull the profile towards work they no longer want.

**The rest.** Custom profile URL, contact info, location and industry set correctly, recommendations (suggest two people to ask, and what to ask them to mention), licences and education kept accurate.

**Keywords.** List the eight to twelve terms the target visitor would type into search, taken from how that audience talks (ask the person, or read the job ads or client briefs they share). Use them where they read naturally in the headline, About and Experience. Don't stuff them.

Throughout:

- **Never invent** a credential, client, number or title. Where proof would strengthen a line and you don't have it, write the line with a marked gap, e.g. `[how many? over what period?]`, and add it to the proof list.
- Keep to the patterns the person actually uses, and away from those in [references/ai-tells.md](references/ai-tells.md). Profiles are full of "results-driven professionals passionate about leveraging synergies"; the plain version stands out.
- If code can run, check lengths with `python scripts/check_draft.py about.txt --kind about` and `--kind headline`.

## What to hand back

```
Who this profile is for: <visitor> → <what they should do>

What a visitor sees now: <two or three honest sentences>

Headline (three options, with character counts)
About (rewritten, with count, and the first two lines marked as "shown before see more")
Featured: <what to pin, in order>
Experience: <rewritten entries>
Skills: <top ones, in order; ones to drop>
Other fixes: <URL, contact info, recommendations to request>
Keywords used: <list>

Proof I still need from you
- <gap> → <where it goes>
```

If the person wants a document they can keep and edit, offer to put this in one.

## After the rewrite

Suggest they look at the profile on a phone, logged out or in a private window, and read only the first screen. If the answer to "what does this person do, and for whom?" isn't there, the headline or the first line of About still needs work.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
