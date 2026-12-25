---
name: atomos-linkedin-hook-generator
description: "Writes opening lines (hooks) for a LinkedIn post: several distinct, truthful options that fit in the part of the post shown before 'see more', ranked with reasons. Use this whenever someone asks for a hook, a first line, an opener, a better start, a scroll-stopper, or says their LinkedIn post 'starts slow' or 'nobody clicks see more', and whenever a finished draft needs a stronger opening. Works from a draft or from a topic."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Hook Generator

The first line of a LinkedIn post is the only part most people see. Give the person a set of real choices for it, each one true to the post underneath.

Read [references/platform-rules.md](references/platform-rules.md) for the fold, and [references/voice-profile.md](references/voice-profile.md) if you don't yet know how the person writes.

## What you need

A draft is best. A topic plus a few facts will do. If you have only a topic and no facts, ask for the one detail that would make someone say "wait, really?" before writing anything, because a hook with nothing specific behind it is clickbait.

## Method

1. **Find what's already there.** Read the draft for the most specific, surprising or costly true thing in it. Drafts usually open with background and bury this in the third or fourth paragraph. Moving it to the top is often the whole job. If you find it, say where it was.
2. **Write eight openings across different angles.** [references/hook-angles.md](references/hook-angles.md) lists eight angles with the reasoning for each. Use at least five different ones so the options are really different, not eight rewordings.
3. **Hold each to these rules:**
   - Makes sense alone, in 140 characters or fewer. A second line may follow, but the first must not depend on it.
   - True, and paid off by the post. If the post doesn't deliver what the line promises, rewrite the line or tell the person what the post would need.
   - Says something specific. A number, a name, a moment, an amount of time or money.
   - Sounds like the person. Check the voice profile.
   - Avoids the stock openers in [references/ai-tells.md](references/ai-tells.md) and the patterns everyone has seen: "I did X. Here's what I learned.", "Nobody talks about this.", "Stop doing X.", "Unpopular opinion:".
4. **Rank the best three** and give one plain sentence of reasoning for each: who it will stop, and why.

If code can run, check lengths and patterns instead of estimating:

```bash
python scripts/check_draft.py hooks.txt --kind headline
```

## What to hand back

```
Best three
1. <hook>  (<n> characters, <angle>)
   Why: <one sentence>
2. ...
3. ...

Five more
4. <hook>  (<n>, <angle>)
...

Found in your draft: <the buried line and where it was, or "nothing buried; these are new">
If you pick 1, change this in the post: <any edit needed so the post still flows, or "nothing">
```

## Limits worth stating

No opening line can rescue a post with nothing in it. If the draft has no specific content, say so kindly and ask for the material; the `atomos-linkedin-post-writer` skill, if installed, covers how to draw it out.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
