<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn AI Tell Checker (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Checks a LinkedIn post, comment, headline or About section for the patterns that make readers assume AI wrote it, and reports what it found with a density score, the exact lines, and how to fix each. Use this whenever someone asks 'does this sound like AI?', 'will people think ChatGPT wrote this?', wants a draft checked, scanned or scored for AI-sounding language before posting, or asks whether a text will pass an AI detector (it explains honestly what can and can't be known).

---

Tell the person, before they post, how their draft will read to someone who has seen a lot of AI text: what gives it away, where, and what to do about it. This is a check of the writing. It is not an AI detector and must not be presented as one.

Read the section "Reference: ai-tells.md" in this file. It lists the mechanical patterns the script counts and the content-level ones only a reader can judge.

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

---

# Reference: ai-tells.md

Readers on LinkedIn have seen enough unedited AI text to spot it in a line or two, and once they do, they stop reading and stop trusting the author. The tells below are habits of that text. People write some of them too, so one on its own means little. Several together are the signal.

`scripts/check_draft.py` counts the mechanical ones, where the skill ships it. The ones marked (read) need a reader's judgement.

### Words

Words that rarely appear in ordinary speech but appear constantly in AI drafts:

delve, tapestry, realm, landscape (as a metaphor), leverage, robust, seamless, meticulous, pivotal, crucial, paramount, foster, elevate, unlock, unleash, harness, empower, streamline, supercharge, revolutionize, transformative, groundbreaking, cutting-edge, game-changer, ever-evolving, fast-paced, holistic, synergy, multifaceted, intricate, underscore, embark, treasure trove.

Intensifiers that add emphasis and no information: truly, absolutely, incredibly, remarkably, effortlessly, ultimately, undoubtedly.

Fix: say the plain thing. "We leverage robust automation" becomes "a script does it every night".

### Stock phrases

- "In today's fast-paced world…"
- "Let's dive in." "Let's unpack this."
- "Here's the thing." "Here's the kicker."
- "The result?" "The best part?"
- "Let that sink in." "Read that again."
- "I'm thrilled to announce…" "I'm humbled to share…"
- "It's worth noting that…" "At the end of the day…" "When it comes to…"
- Ending on "Thoughts?" or "Agree?"

Fix: delete the phrase and see whether the sentence after it still stands. It nearly always does.

### Sentence shapes

- **Contrast frame.** "Success isn't about talent. It's about consistency." The first half sets up a view nobody held so the second half can knock it down. State the point directly.
- **Not only… but also.**
- **No X. No Y. Just Z.**
- **Staccato triad.** "Faster. Cheaper. Better." Three short fragments in a row for rhythm.
- **Question answered in one word.** "Did it work? Absolutely."
- **Colon reveal.** "The secret: show up."
- **Groups of three by reflex.** Every list has exactly three items, every sentence three adjectives. Use the number of things there actually are.
- **Em dashes** doing the work of commas, colons and brackets.

### Layout

- Every paragraph is a single line, top to bottom.
- Sentences are all about the same length, so there is no rhythm.
- Bold or italic made from Unicode letters (they also break screen readers and search).
- Emoji as bullet points on every line.
- A wall of hashtags.

### Content (read)

- Claims any company or person could make. No names, numbers, dates or places.
- A neat moral in the last line that restates the post.
- Balanced paragraphs that each make one tidy point, with nothing left uneven, uncertain or personal.
- "Many people think…", "Studies show…" with no source.
- A story with no detail only the author would know.

Fix: ask the person for the detail. What was the number? Who said it? What went wrong first? Real specifics are the one thing a model cannot supply, which is why they read as human.

### What not to do

- Don't add typos, slang or random errors to seem human. It makes the writing worse and it is a small lie.
- Don't swap each flagged word for a rarer synonym. The sentence is usually the problem, not the word.
- Don't strip everything until the post has no voice. If the person really does say "absolutely" all the time, keep it.

### What this list cannot do

It cannot prove who or what wrote a text, and it cannot tell you what an AI detector will say. Detectors are wrong in both directions. The goal is narrower and more useful: writing that sounds like the person and gives the reader something specific.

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
