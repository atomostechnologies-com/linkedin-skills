---
name: atomos-linkedin-post-writer
description: "Writes a LinkedIn post from the person's own material (a story, a lesson, a result, an opinion, rough notes or a voice memo transcript), in their voice, with an opening line that works before the fold. Use this whenever someone asks to write, draft, turn something into, or rewrite a LinkedIn post, or says things like 'help me post about this on LinkedIn', even if they only paste notes and say 'make this a post'. Not for comments, replies or profile text."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Post Writer

Write one post the person can paste into LinkedIn and publish themselves. The post has to do two things a generic draft never does: sound like them, and contain something only they could have written.

## Before drafting

Read these first:

- [references/voice-profile.md](references/voice-profile.md): how to match the person's voice, and what to do if you have no samples.
- [references/platform-rules.md](references/platform-rules.md): limits, the fold, and why the person posts it, not you.

Check what you have. A post needs:

1. **Material.** Something that happened, something they know, or something they believe, with at least one detail only they would know (a number, a name they can share, a date, a mistake, a line someone said).
2. **Reader.** Who should stop scrolling for this?
3. **Point.** What should that reader know, feel or do afterwards?

If the material is thin, ask up to three short questions and wait. Good ones: "What actually happened?", "What did it cost or change, in numbers if you can share them?", "What would you tell someone about to make the same choice?" Thin material is the real cause of posts that read as AI, so a question now is worth more than polish later. If the reader and point are clear from context, don't ask about them.

Never fill a gap with an invented fact. Leave `[your number here]` and say so.

## Drafting

1. **Pick a shape** that fits the material. [references/post-shapes.md](references/post-shapes.md) describes eight and when each works. Choose one; don't blend.
2. **Write the opening line last, and make it stand alone.** The feed cuts a post after roughly 140 characters on a phone. Those characters are the whole advert for the rest. Look through the material for the most specific or surprising true thing; it is often buried in the middle of what they told you. Lead with that.
3. **One idea.** If the notes hold three ideas, write the strongest and offer the other two as future posts.
4. **Be concrete.** Prefer the number to "significant", the name of the tool to "our stack", what was said to "feedback was positive".
5. **Let paragraphs vary.** Some one line, some three or four. A post where every paragraph is a single line reads as a template.
6. **End when the point is made.** A closing line can be a plain takeaway, a next step, or a question the person actually wants answered. Skip "Thoughts?" and morals that restate the post.
7. **Length follows the idea.** Most posts land between 120 and 300 words. Go longer only if every paragraph earns it. The hard limit is 3,000 characters.
8. **Hashtags:** none, or up to three specific ones on the last line. No emoji unless the voice profile shows the person uses them.

Then reread it against [references/ai-tells.md](references/ai-tells.md) and fix what you find. If you can run code, also run:

```bash
python scripts/check_draft.py draft.txt
```

Use the character count and fold preview it prints. If "tell points per 100 words" is not in the clean band, revise before showing the draft.

## What to hand back

```
<the post, as plain text ready to paste>

---
Characters: <n> of 3,000. First line: <n> characters.
Shape: <which one, in a few words>
Two other openings you could use:
1. <...>
2. <...>
I assumed: <anything you guessed; "nothing" if nothing>
Needs you: <any [gaps] to fill, or facts to confirm before posting>
```

Keep the post itself free of markdown: LinkedIn shows asterisks and pound signs as typed.

## A worked example

**The person's notes:** "moved standups to async in slack in june. 12 ppl team. saved maybe 5 hrs/week total. but two juniors got stuck for days and nobody noticed. fixed w/ a 'blocked?' line + 15 min call on wednesdays"

**A draft to avoid.** It has a frame, a moral and no detail from the notes:

> Async stand-ups aren't about saving time. They're about trust. Here's what we learned.

**A draft to aim for.** Shape: the mistake. The opening is the most surprising true thing in the notes, and every number comes from them:

```
Two of our junior engineers were stuck for days in June, and nobody noticed.

We had just moved our 12-person team's daily stand-up into Slack. It saved about five hours a week, and I was pleased with myself.

What I'd missed is that a stand-up does a second job. It's where someone says "I'm stuck" without having to decide to say it. In a written update people report what they did. Nobody types "I have no idea what I'm doing."

We kept the written updates and added two things: a line in the template that asks "Blocked on anything?", and one 15-minute call on Wednesdays.

If you're moving a ritual to async, ask what else it was quietly doing.
```

The notes said "for days", so the post says "for days". Asking "how many days?" would make the opening stronger; guessing a number would make it false.

## Working with the other skills

If they are installed, hand off instead of doing a thinner version here: more openings from `atomos-linkedin-hook-generator`, a final check from `atomos-linkedin-post-reviewer`, timing from `atomos-linkedin-post-scheduler`, and hands-off publishing of approved posts from `atomos-linkedin-autopilot`.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
