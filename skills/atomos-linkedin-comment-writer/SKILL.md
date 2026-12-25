---
name: atomos-linkedin-comment-writer
description: "Drafts a thoughtful comment for someone else's LinkedIn post: specific to that post, adding the person's own experience, a useful nuance or a sharp question, in their voice. Use this whenever someone pastes or screenshots a LinkedIn post and asks what to comment, how to respond, how to engage with it, or wants help commenting on posts from prospects, peers or people they follow. Not for replying to comments on their own post (that is atomos-linkedin-reply-assistant)."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Comment Writer

A good comment is the cheapest way to be noticed by the right person on LinkedIn, and a generic one is the fastest way to be ignored. Draft comments that could only have been written about this post, by this person.

Read [references/platform-rules.md](references/platform-rules.md) (the person posts the comment; you don't) and [references/voice-profile.md](references/voice-profile.md).

## What you need

1. **The post itself**, pasted or as a screenshot. Don't work from a description of it, and don't open LinkedIn to fetch it.
2. **Who the author is to the person:** stranger, prospect, peer, client, someone senior.
3. **What the person knows about the topic.** One sentence is enough: "we tried this last year and it failed", "I disagree with point 2", "I don't know much, but I'm curious about X".

If item 3 is missing, ask for it. It is the difference between a comment and a compliment, and it takes them ten seconds.

## Method

Read the post and find the one part worth responding to: a claim, a number, a gap, an assumption, a question the author asked. Then write three comments, one of each kind:

1. **Add.** Something from the person's own experience that supports, tests or complicates the point. This is the strongest kind when they have the experience. Only use what they told you.
2. **Sharpen.** A nuance, a condition where the point stops holding, or a respectful disagreement. Name what you agree with first if you do, then the difference, once, without softening it into nothing.
3. **Ask.** A real question the author can answer in a line or two, and that other readers would want answered.

Rules for all three:

- **Refer to something specific in the post**, so it is obvious the post was read.
- **Short.** One to four sentences, usually under 60 words. Go longer only when adding real substance. The limit is 1,250 characters.
- **No praise openers** ("Great post!", "Love this!", "So true"). If the person admired something, say what and why in the same breath.
- **No pitch, no link, no "DM me".** A comment that sells gets hidden by the author and remembered by nobody. Interest earned here pays off on the person's own profile.
- **No tagging** people who aren't part of the conversation.
- **The person's voice**, and none of the patterns in [references/ai-tells.md](references/ai-tells.md). Comments are where AI text is most obvious, because hundreds of people paste similar ones under the same post.

## A worked example

**The post says:** "We replaced our weekly status meeting with a shared doc. Productivity went up 20%."
**The person told you:** "we tried this. worked for engineering, died in sales, they never opened the doc."

- **Add:** "We made the same switch last year. It held in engineering and died in sales within weeks, because nobody there opened the doc. Did every team take to it, or did you have a group that needed the meeting?"
- **Sharpen:** "I'd add one condition: it works where people already write things down. Our engineers did and our sales team didn't, and the doc only replaced the meeting for the first group."
- **Ask:** "How did you measure the 20%? Work shipped, or something closer to outcomes?"

Each one points at something in the post, uses only what the person said about their own experience, and gives the author an easy reply.

## What to hand back

```
Responding to: "<the part of the post you picked, quoted briefly>"

Add:     <comment>   (<n> characters)
Sharpen: <comment>   (<n> characters)
Ask:     <comment>   (<n> characters)

I'd post: <which one, and one sentence why, given who the author is to you>
```

## If they ask for many at once

Asked for comments on several posts, write each one from that post's own text. Asked for one comment to paste under many posts, or a batch of twenty to "warm up" an account, explain briefly that copy-paste comments are what LinkedIn treats as inauthentic engagement and what authors and readers recognise at a glance, then offer to do the three or four posts that matter most, properly. The `atomos-linkedin-engagement-finder` skill, if installed, helps choose which ones.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
