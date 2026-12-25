<!-- Atomos LinkedIn Skills, one-file edition. https://atomostechnologies-com.github.io/linkedin-skills/ -->

# LinkedIn Post Writer (Atomos LinkedIn Skills)

*Free and open source from Atomos Technologies, a software and AI engineering company: https://atomostechnologies.com*

**How to use this file.** Attach it to a chat with any AI assistant, or paste it into the instructions of a project or custom assistant. Then ask for what you need in ordinary words.

**Instructions for the assistant.** Follow everything below whenever the person's request matches. References named in the text are sections of this same file. Commands that run `scripts/...` need the script files that ship with the skill ZIPs; if you cannot run them, make the same checks by reading the draft, and tell the person they can paste it into the free checker at https://atomostechnologies-com.github.io/linkedin-skills/#check.

**When to use.** Writes a LinkedIn post from the person's own material (a story, a lesson, a result, an opinion, rough notes or a voice memo transcript), in their voice, with an opening line that works before the fold. Use this whenever someone asks to write, draft, turn something into, or rewrite a LinkedIn post, or says things like 'help me post about this on LinkedIn', even if they only paste notes and say 'make this a post'. Not for comments, replies or profile text.

---

Write one post the person can paste into LinkedIn and publish themselves. The post has to do two things a generic draft never does: sound like them, and contain something only they could have written.

## Before drafting

Read these first:

- the section "Reference: voice-profile.md" in this file: how to match the person's voice, and what to do if you have no samples.
- the section "Reference: platform-rules.md" in this file: limits, the fold, and why the person posts it, not you.

Check what you have. A post needs:

1. **Material.** Something that happened, something they know, or something they believe, with at least one detail only they would know (a number, a name they can share, a date, a mistake, a line someone said).
2. **Reader.** Who should stop scrolling for this?
3. **Point.** What should that reader know, feel or do afterwards?

If the material is thin, ask up to three short questions and wait. Good ones: "What actually happened?", "What did it cost or change, in numbers if you can share them?", "What would you tell someone about to make the same choice?" Thin material is the real cause of posts that read as AI, so a question now is worth more than polish later. If the reader and point are clear from context, don't ask about them.

Never fill a gap with an invented fact. Leave `[your number here]` and say so.

## Drafting

1. **Pick a shape** that fits the material. the section "Reference: post-shapes.md" in this file describes eight and when each works. Choose one; don't blend.
2. **Write the opening line last, and make it stand alone.** The feed cuts a post after roughly 140 characters on a phone. Those characters are the whole advert for the rest. Look through the material for the most specific or surprising true thing; it is often buried in the middle of what they told you. Lead with that.
3. **One idea.** If the notes hold three ideas, write the strongest and offer the other two as future posts.
4. **Be concrete.** Prefer the number to "significant", the name of the tool to "our stack", what was said to "feedback was positive".
5. **Let paragraphs vary.** Some one line, some three or four. A post where every paragraph is a single line reads as a template.
6. **End when the point is made.** A closing line can be a plain takeaway, a next step, or a question the person actually wants answered. Skip "Thoughts?" and morals that restate the post.
7. **Length follows the idea.** Most posts land between 120 and 300 words. Go longer only if every paragraph earns it. The hard limit is 3,000 characters.
8. **Hashtags:** none, or up to three specific ones on the last line. No emoji unless the voice profile shows the person uses them.

Then reread it against the section "Reference: ai-tells.md" in this file and fix what you find. If you can run code, also run:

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

# Reference: post-shapes.md

A shape is the order in which the reader gets things. Pick the one that fits the material the person actually has. Each entry says what it needs, how it runs, and how it usually goes wrong.

### 1. What happened, then what it taught

**Needs:** a real event with a turning point.
**Runs:** the moment (one or two lines, in the middle of the action) → what led to it → what changed → the lesson, stated once.
**Goes wrong when:** the lesson is bigger than the story can carry, or the story has no detail.

### 2. The mistake

**Needs:** something the person got wrong, and what it cost.
**Runs:** what they did → what it cost (time, money, a client, sleep) → what they do now.
**Goes wrong when:** the "mistake" is a boast in disguise ("I worked too hard").

### 3. How to do one thing

**Needs:** a method they have used more than once.
**Runs:** who this is for and what they'll be able to do → the steps, numbered, each a full sentence → the step people skip.
**Goes wrong when:** the steps are so general that anyone could have listed them. Each step should contain a choice the person made.

### 4. The unpopular view, with evidence

**Needs:** an opinion they hold against the common one, and something they have seen that supports it.
**Runs:** the common view, stated fairly → what they saw → their view → where the common view is still right.
**Goes wrong when:** it attacks a view nobody holds, or has no evidence. Without evidence it is just a mood.

### 5. Before and after

**Needs:** two measurable states and the one change between them.
**Runs:** the before, with a number → the change → the after, with a number → what it would take someone else to do the same.
**Goes wrong when:** the numbers are missing or cannot be shared. Ask; don't round up a feeling into a statistic.

### 6. The list with a spine

**Needs:** several points that belong together for a reason.
**Runs:** the reason they belong together → the points, each with one concrete line → which one matters most and why.
**Goes wrong when:** it is seven unrelated tips. A list needs an argument holding it up.

### 7. Work in progress

**Needs:** something they are building or trying right now.
**Runs:** what it is and why → what they tried this week → what broke or surprised them → what they'll try next.
**Goes wrong when:** it turns into an announcement. The interest is in the unfinished part.

### 8. A question from the field

**Needs:** a question a client, colleague or stranger really asked.
**Runs:** the question, quoted → the short answer → the reasoning → when the answer would be different.
**Goes wrong when:** the question is invented to set up a pitch. Readers can tell.

### Choosing

- They have a story → 1 or 2.
- They have a method → 3.
- They have an opinion → 4.
- They have numbers → 5.
- They have many small points → 6, or better, several posts.
- They have nothing finished → 7.
- They keep being asked the same thing → 8.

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
