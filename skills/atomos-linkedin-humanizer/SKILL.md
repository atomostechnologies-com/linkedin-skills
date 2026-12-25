---
name: atomos-linkedin-humanizer
description: "Rewrites an AI-sounding LinkedIn draft so it reads like the person wrote it: removes the stock words, sentence shapes and layouts readers recognise as machine-written, restores the person's voice and asks for the real details the draft is missing, without changing the meaning or inventing anything. Use this whenever someone says a draft sounds like AI, ChatGPT, robotic, generic, corporate or 'not like me', asks to humanize, de-AI or make a post, comment or About section sound natural, or pastes text and asks to make it sound human."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Humanizer

A draft reads as machine-written for two reasons: the way it is phrased, and what is missing from it. Fix both. The phrasing you can repair yourself. The missing part, the detail only the author knows, you have to ask for.

Read [references/ai-tells.md](references/ai-tells.md) in full before editing; it is the working list for this skill. Read [references/voice-profile.md](references/voice-profile.md) for the voice to edit towards.

## What you need

- The draft.
- The person's voice: a profile, or two or three things they wrote themselves. Without it you can make the text plain, but you can't make it theirs. Say so and ask once.

## Method

**1. Measure first, if code can run.**

```bash
python scripts/check_draft.py draft.txt          # or --kind comment / about / headline
```

Keep the output; you will compare against it at the end. If code can't run, go through the reference list by hand.

**2. Fix structure before words.** Swapping "leverage" for "use" inside a sentence built on a contrast frame leaves the frame. In this order:

- **Whole-post shape.** If every paragraph is one line, regroup into paragraphs of uneven length. If the last line restates the post as a moral, cut it and see whether the post ends better on the line before.
- **Sentence shapes.** Rewrite contrast frames ("isn't about X, it's about Y") as the direct claim. Break up staccato triads. Turn self-answered questions into statements. Replace em dashes with the comma, full stop or brackets the sentence needs.
- **Stock phrases.** Delete them and check the sentence still stands.
- **Words.** Replace each flagged word with what the person would say out loud. Often that means rewriting the clause ("leverages robust automation" → "a script runs it every night").
- **Rhythm.** Read it through. If the sentences march at one length, let a long one run and follow it with a short one, where the sense allows.

**3. Find what's missing.** Mark every claim that any person or company could have made: no number, name, date, place or example. For each, ask the person for the real detail in one short question. List these; don't guess the answers. If they aren't available to answer now, leave a visible gap such as `[what was the number?]` so the post can't go out with a blank filled by fiction.

**4. Match the voice.** Apply the profile: their sentence length, their words, their spelling, the way they start and stop. Keep quirks that are really theirs, even ones on the tells list.

**5. Check you kept the meaning.** Every claim in the original is still there or deliberately removed, and nothing has been added. Facts, numbers and names are unchanged.

**6. Measure again** and compare with step 1.

## A worked example

**Before:**

> In today's fast-paced world, effective communication isn't just about speaking. It's about listening. I'm thrilled to share three key lessons that truly transformed our support team.

**After:**

> Our support team stopped interrupting customers in [which month?]. Three things changed after that.

**Still needs you:** which month, and what were the three things? The draft promises lessons and never states one.

The rewrite removed a stock opener, a contrast frame, an announcement phrase and two intensifiers. What it could not do is supply the content, so it asks. A humanized draft with nothing in it is still an empty draft.

## What not to do

- Don't add typos, filler ("honestly", "tbh") or slang to seem casual. It reads as an imitation of a person.
- Don't trade each flagged word for a fancier one.
- Don't shorten for its own sake. If a paragraph is carrying real content, it stays.
- Don't promise the result will pass an AI detector. Detectors are unreliable in both directions, and this skill isn't built to fool one. Its aim is that readers hear the author. If the person's employer or client requires them to disclose AI help, a rewrite doesn't change that.

## What to hand back

```
<the revised text, plain, ready to paste>

---
Before → after: <tell points per 100 words, or a one-line description if code didn't run>
What changed
- <change> : <why, in a few words>
...
Still needs you
- <question about a missing detail> → goes in: "<the sentence with the gap>"
Kept on purpose: <any flagged habit that is really theirs>
```

If more than about half the draft had to be rewritten, say so, and suggest starting from their own notes with the `atomos-linkedin-post-writer` skill next time; it is faster than repairing a generic draft.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
