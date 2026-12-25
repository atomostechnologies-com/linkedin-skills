---
name: atomos-linkedin-ai-tell-checker
description: "Checks a LinkedIn post, comment, headline or About section for the patterns that make readers assume AI wrote it, and reports what it found with a density score, the exact lines, and how to fix each. Use this whenever someone asks 'does this sound like AI?', 'will people think ChatGPT wrote this?', wants a draft checked, scanned or scored for AI-sounding language before posting, or asks whether a text will pass an AI detector (it explains honestly what can and can't be known)."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn AI Tell Checker

Tell the person, before they post, how their draft will read to someone who has seen a lot of AI text: what gives it away, where, and what to do about it. This is a check of the writing. It is not an AI detector and must not be presented as one.

Read [references/ai-tells.md](references/ai-tells.md). It lists the mechanical patterns the script counts and the content-level ones only a reader can judge.

## Method

**1. Run the count**, if code can run:

```bash
python scripts/check_draft.py draft.txt --kind post     # comment | reply | headline | about
python scripts/check_draft.py draft.txt --json          # full detail
```

The script reports length against LinkedIn's limit, the text shown before "see more", and every flagged word, phrase, sentence shape and layout habit, with a **tell points per 100 words** figure (a stock word scores 1, a stock phrase 2, a sentence shape 3) in three bands:

| Band | Tell points per 100 words | Meaning |
| --- | --- | --- |
| clean | under 1.5 | Nothing stands out |
| some | 1.5 to under 4 | A few patterns worth a second look |
| heavy | 4 or more | Many readers will take it for unedited AI text |

The bands are a rule of thumb from the pattern list, not a measured probability. Say that if the person asks what the number means.

If code can't run, go through the reference by hand and report findings without a number. Don't estimate a score.

**2. Read it as a person would.** The script can't see the tells that matter most:

- Could another company or person post this unchanged? Which lines?
- Is there any detail only the author would know?
- Does the last line just restate the post?
- Are the paragraphs suspiciously even, each making one tidy point?
- Is anything claimed ("studies show", "most teams") without a source?

**3. Weigh it.** A flagged word in a post full of real detail is nothing. A clean score on a post with no specifics is still a generic post. Judge the whole and say which it is. If the person's own writing samples show they use a flagged habit, don't count it against them.

## What to hand back

```
Verdict: <reads like you | needs one pass | reads as unedited AI>  — <one sentence why>

Count: <n> tell points per 100 words (<band>), <chars> of <limit> characters
Shown before "see more": "<text>"

What gives it away
1. "<the exact line>" — <what the pattern is> → <how to fix it>
2. ...

What the count can't see
- <content-level finding, with the line>

Fine as it is: <things that were flagged but are okay here, and why>
```

Keep the list to what matters; five precise findings help more than twenty.

Don't rewrite the draft unless asked. If they want it fixed, the `atomos-linkedin-humanizer` skill does that; without it, offer a revised version yourself.

## If they ask "will this pass an AI detector?"

Answer straight:

- Nobody can promise that, including this skill. Detectors disagree with each other, flag human writing and miss machine writing.
- This check doesn't run any detector. It counts known patterns and reads for specificity.
- What can be said is how it reads to people, and that is what affects whether they keep reading.
- If they have to meet a rule (an employer's policy, a publication's, a client's), the rule is about how the text was made, and the honest route is to follow it or disclose, not to disguise the text.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
