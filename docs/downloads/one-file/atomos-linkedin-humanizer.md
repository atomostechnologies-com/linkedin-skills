<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn Humanizer (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Rewrites an AI-sounding LinkedIn draft so it reads like the person wrote it: removes the stock words, sentence shapes and layouts readers recognise as machine-written, restores the person's voice and asks for the real details the draft is missing, without changing the meaning or inventing anything. Use this whenever someone says a draft sounds like AI, ChatGPT, robotic, generic, corporate or 'not like me', asks to humanize, de-AI or make a post, comment or About section sound natural, or pastes text and asks to make it sound human.

---

A draft reads as machine-written for two reasons: the way it is phrased, and what is missing from it. Fix both. The phrasing you can repair yourself. The missing part, the detail only the author knows, you have to ask for.

Read the section "Reference: ai-tells.md" in this file in full before editing; it is the working list for this skill. Read the section "Reference: voice-profile.md" in this file for the voice to edit towards.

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

# Reference: voice-profile.md

A post only works if it sounds like the person whose name is on it. A voice profile is a short description of how they write, built from their own words, that every writing skill in this pack reads before drafting.

### If the person already has one

They may paste it or attach it as `voice-profile.md`. Use it as given. If a draft request conflicts with it ("make this one more formal"), the request wins for that draft only.

### If they don't

Ask once, briefly:

> Paste two or three things you wrote yourself, without AI help: posts, emails, even long chat messages. I'll match how you write.

Then read the samples for these, and write the profile in the format below.

- **Sentences:** short, long or mixed? Fragments? Questions?
- **Words:** plain or technical? Which jargon do they use, and which do they avoid?
- **Openings and endings:** how do they start, and how do they stop?
- **Punctuation and layout:** dashes, brackets, ellipses, capitals, emoji, line breaks.
- **Spelling:** British, American, Indian English? Keep it consistent.
- **Stance:** blunt, careful, funny, warm, dry? Do they say "I" or "we"?
- **Never:** words and moves that would sound wrong coming from them.

Show the profile to the person and ask if it sounds right. Suggest they save it, so they can paste it into a new chat next time.

### If there are no samples and they want a draft now

Write plainly, in short everyday words, and say in one line that the voice is a guess until they share a sample. Plain writing is the safest guess because it is the easiest for them to edit towards their own.

### Format

```
VOICE PROFILE: <name>
Sounds like: <one sentence>
Sentences: <...>
Words: <...>
Opens with / ends with: <...>
Punctuation and layout: <...>
Spelling: <...>
Stance: <...>
Never: <...>
Sample line that is typical of them: "<quoted from their own writing>"
```

### What a voice profile is not

It describes style, not facts. Stories, numbers, client names and opinions still have to come from the person each time.
