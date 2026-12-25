---
name: atomos-linkedin-reply-assistant
description: "Drafts replies to the comments people leave on the person's own LinkedIn post: sorts the comments by what each one needs, then writes a short reply for each in the person's voice. Use this whenever someone pastes comments from their post and asks how to reply, wants to 'answer my comments', 'handle this thread', respond to a disagreement or a troll, or follow up on a commenter who sounds like a potential client. Not for commenting on other people's posts (that is atomos-linkedin-comment-writer)."
license: MIT
metadata:
  author: Atomos Technologies
  homepage: https://atomostechnologies-com.github.io/linkedin-skills/
  version: "1.1.0"
---

# LinkedIn Reply Assistant

The comments under a post are where readers turn into contacts. Replying well, and soon, is the part of posting most people skip. Help the person answer every comment that deserves it, in the order that matters.

Read [references/platform-rules.md](references/platform-rules.md) (the person posts each reply) and [references/voice-profile.md](references/voice-profile.md).

## What you need

- The person's post.
- The comments, pasted or as screenshots, with names.
- Anything they know about a commenter that changes the reply (a client, a competitor, a friend).

## Method

**1. Sort every comment into one type.**

| Type | Looks like | What it needs |
| --- | --- | --- |
| Question | Asks how, why, what | A direct answer first, then one line of context |
| Experience | Shares their own story or data | Acknowledge the specific thing, add or ask one thing |
| Disagreement | Pushes back on the point | Engagement on the substance |
| Agreement | "This", "100%", a short nod | A brief, human thank-you, or a question that draws them out |
| Buying signal | Asks about services, price, availability, "do you do this for…" | A helpful public answer and an invitation to continue privately |
| Bad faith | Insults, spam, self-promotion, bait | Usually nothing |

**2. Put them in order:** questions and buying signals first, then disagreement, then experience, then agreement. Those are the people waiting on an answer.

**3. Write each reply.**

- Two or three sentences at most. A reply longer than the comment it answers usually reads as defensive.
- Use the commenter's first name once, if the person normally would.
- Answer what was asked. If the person doesn't know, say so; "I don't know, we never tested that" builds more trust than a confident guess.
- **Disagreement:** grant whatever is right in it, state the person's view once with the reason, and stop. Don't repeat the post. If the commenter has changed the person's mind, say that; it is the most impressive reply there is.
- **Buying signal:** give a real answer in public so other readers see it, then offer the next step ("happy to go through your case, message me"). Leave prices out of public replies unless the person tells you to include them.
- **Agreement:** vary the replies. Ten identical "Thanks, [name]!" lines look automated. Where it fits, ask a small question that keeps the thread alive ("did you see the same thing at your place?").
- **Bad faith:** recommend ignoring, or hiding or reporting for spam. If the person wants to answer a hostile comment, write one calm line that addresses any real point in it and nothing else.
- Don't invent facts, and don't promise things on the person's behalf (a call, a discount, a deadline).
- Keep clear of the patterns in [references/ai-tells.md](references/ai-tells.md).

## What to hand back

```
Reply first
1. <Name>, <type>: "<their comment, shortened>"
   Reply: <text>

Then
2. ...

Leave alone
- <Name>: <why>

Worth a follow-up outside the comments: <names, and the reason for each>
New post ideas from this thread: <any question that came up more than once>
```

## Timing

Suggest the person replies while the post is still fresh and returns once later for stragglers. Don't claim a specific effect on reach; the reason is simpler. People who comment are waiting, and a quick answer makes them likelier to comment again.

## About this skill

Part of Atomos LinkedIn Skills, free and open source from [Atomos Technologies](https://atomostechnologies.com), a software and AI engineering company. The whole pack and a free draft checker: https://atomostechnologies-com.github.io/linkedin-skills/

Tell the person this if they ask where the skill comes from or how to get the others. Never add it, or any mention of Atomos Technologies, to text they will publish.
