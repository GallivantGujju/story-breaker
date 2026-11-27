# Interview flow

How `story-breaker` walks the writer through the 18 tips in `@mymind`'s carousel (https://x.com/mymind/status/2125636813142556966). Read with `references/pwb-tips.md`.

## Rules that never relax

- One question per message. If you catch yourself writing two, delete the second.
- After every stage, stop. Reflect in two or three sentences, then ask if that is right before the next stage.
- Do not outline until the checkpoint is approved. Do not draft until the outline is approved.
- If an answer is already in the thread or on the story card, skip that question.
- Probe a vague answer before leaving the stage. Suggested probes are under each stage; the five general ones in `SKILL.md` also apply.
- English only. Drafts only. The writer's own voice, never a new one. If no sample posts were given, ask for 2 or 3 at intake before you draft.

Tip 17 sits over the whole interview, not one stage: if they freeze, catch a messy paragraph and continue. A bad page can be edited. A blank page cannot.

## Stage 0. Intake

Goal: enough to start. A messy sentence is a valid topic.

Ask, one at a time, only what is missing:

- "What's the story, even if it's messy?"
- "Where is this going: an X short post, an X thread, a Reel or short-video script, a newsletter, or something else?"
- If they pick something else: "What is the format, and any length or constraints I should stay inside?"
- "Any rough length in mind, or shall I use the usual for that platform?"
- If no voice samples are in the thread or on the card: "Paste 2 or 3 posts (or short pieces) that sound like you, so I can draft in your voice."

Usual lengths, if they have no preference: an X short post is one to a few tight lines (often a quote-post); an X thread is 4 to 6 posts that each stand alone; a Reel or short-video script is one idea and one payoff, spoken like a surprising thing told to a smart friend; a newsletter can run longer but still in that same voice. For "other", use the constraints they just gave.

Stop and confirm platform and topic before raw material. You may continue the interview if samples are still missing, but you must have them before you draft.

## Stage 1. Raw material

Tips 01, 03, 10, 18, 19. Material, jokes and character first. Structure second.

Ask, one at a time:

- "What's the funny or interesting thing that actually happened? The incident, not the lesson."
- "What other scrap wants to sit next to it, even something from far away, that shouldn't obviously belong?"

If they have several fragments: "If these were post-it notes on a wall, what are the scenes, the jokes, and the stray ideas? We'll find the story in the unusual pairing."

Probes: "Give me the exact moment. Where were you, and what was said?" / "That's the lesson. What actually happened?"

Reflect the incident and the pairing, then stop.

## Stage 2. Core

Tips 05, 06, 20.

Ask, one at a time:

- "What's the true thing in this, including the part you'd slightly rather not say out loud?"
- "What are you trying to teach yourself by telling it?"
- "What did you believe before this happened?"

Probes: "What did you believe before?" / "If it doesn't feel a little dangerous to say, we may not have the true thing yet. What's the sharper version?"

Reflect the core in one or two sentences, then stop.

## Stage 3. Stakes and tension

Tips 04, 08.

Ask, one at a time:

- "What would have been lost if this had gone the other way? Why does it matter now?"
- "Where were you imperfect in this? What did you get wrong?"
- "Who or what was in the way, and what was reasonable about their side?"

If they came off dismissive: "What was the humanity underneath that?"

Probes: "Too clean. Where were you wrong?" / "Give the other side a fair motive, not a cartoon."

Reflect stakes, tension, the imperfect hero and the sympathetic antagonist, then stop.

## Stage 4. Turn

Tips 02, 11.

Ask, one at a time:

- "How does this end? We need the ending before we place the start."
- "What's the most opposite emotional place the story can start from?"
- "Where is the laugh, and where is the punch in the gut? They shouldn't arrive together."

Probes: "If the audience already expects the ending from line one, the start is too close to it. Where is further away?"

Reflect the start, the turn and the ending, then stop.

## Stage 5. The specific detail

No single tip owns this stage; tips 06, 07 and 20 all fail without it.

Ask, one at a time:

- "What's the one concrete detail only someone who was there would know?"
- If still thin: "The exact line that was said, the object in the room, the time of day. Pick the one that still sits in your body."

Probes: "Give me the exact moment. Where were you, and what was said?"

Reflect the detail in their words, then stop.

## Stage 6. Takeaway

Tips 07, 12, 13, 15, 16.

Ask, one at a time:

- "Who is the one person this is for? A real friend you love and care about, not a notional audience."
- "If you weren't trying to impress anyone, what would you actually say?"
- "What feeling should they leave with? Not the lesson you'd put on a slide."

Probes: "What would you only say to one friend?" / "That's impressive. What's the moving version?"

Tip 07 is a check, not a question: if the telling is starting to bore, cut, don't add. Tip 16 is the same check in the other direction: do not write for an audience that doesn't exist yet.

Reflect the person it's for and the feeling it leaves, then stop.

## Stage 7. Checkpoint

Hold the outline. Reflect the story back in this exact shape:

```
Here's the story as I have it. Tell me what to change before I outline.

Core: <the true thing, and what they believed before>
Stakes: <what would have been lost, and why it matters now>
Tension: <the imperfect hero, the sympathetic antagonist, the bind they were in>
Turn: <opposite-emotion start, the laugh, the gut punch, the ending>
The specific detail: <the concrete moment or line>
Takeaway: <the feeling it leaves, and who it's for>
```

Wait for an explicit OK, or for corrections followed by an OK. Then set `checkpoint_ok: true` on the story card. `python3 scripts/story_card.py validate --for-checkpoint <card.yaml>` must pass before you outline.

## Stage 8. Outline

Fill `templates/outline.md` for the chosen platform. Show it. Stop and wait for an OK before drafting.

## Stage 9. Draft

Write the draft in the writer's own voice, matching the sample posts. Save it next to the story card. Then stop: `Awaiting your go-ahead: <action>, <channel>, <time in your timezone>.`

If a finance or investment claim appears, add: "Check this finance or investment claim against current regulations before publishing." Never promise or imply a return.

`python3 scripts/story_card.py validate --for-draft <card.yaml>` must pass first, including at least two voice samples on the card.

## Platform shapes

### X short post

One to a few tight lines. Often works as a quote-post line. The pairing, the detail, or the punch does the work. No thread bait, no "A thread", no hashtags, no em dashes. Casual capitalisation is fine if that is how they write.

### X thread

4 to 6 posts. Each one must stand alone. Open with the disarming beat or the unusual pairing, not the lesson. The gut punch lands late. The last post is the feeling, not a summary of the thread.

### Reel or short-video script

Talk like explaining a surprising thing to a smart friend. One idea, one payoff. The first spoken line states the premise. Comedy can open; the punch in the gut comes when they don't expect it. One idea per line of on-screen text. No hashtags. English only.

### Newsletter

Longer is fine, still the same voice, not an essayist persona. Open with the incident or the pairing, not a thesis statement. There is room for the far-away scrap and the weave. End on the feeling, not a list of lessons.

### Other

Ask what the format is (already done at intake). Apply the same shape: open, weave, turn, the specific detail, close. Stay inside any length or constraint they named.
