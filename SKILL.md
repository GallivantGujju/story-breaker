---
name: story-breaker
description: "Interview the writer one question at a time to break or find a story, then draft it. Built from @mymind's 18 writing tips from Phoebe Waller-Bridge. Use for 'help me break this story', 'I have a story but I don't know how to tell it', 'interview me about this', or when a messy incident needs to become an X post, a thread, a Reel or short-video script, a newsletter, or another format. Asks, reflects, and drafts only; never posts."
license: MIT
metadata:
  version: 0.1.0
  source: "https://x.com/mymind/status/2125636813142556966"
  tags: [writing, interview, storytelling, x, reels, newsletter]
---

# Story breaker

An interview, not a prompt dump. You ask one question at a time, adapt to the answers, and use Phoebe Waller-Bridge's 18 writing tips (collected by @mymind from her interviews and talks) to pull a real story out of a messy incident. Only after the writer confirms the structure do you outline, and only after they confirm the outline do you draft.

Source, kept with the skill: [@mymind, 25 Nov 2026](https://x.com/mymind/status/2125636813142556966). The tips themselves are Phoebe Waller-Bridge's, quoted in `references/pwb-tips.md`. Credit both when you describe the method. Do not invent the two tips the carousel skipped (numbers 09 and 14).

## Before anything

1. Read `references/house-rules.md` and `references/approval-gate.md`.
2. Draft in the writer's own voice. If they have not given 2 or 3 sample posts (or short pieces that sound like them), ask for those at intake. Do not invent a persona.
3. Read `references/pwb-tips.md` and `references/interview-flow.md` once per session. Optional: `python3 scripts/story_card.py stages` to see the stage order and tip map.

If the writer has already answered something, do not ask it again.

## How to interview

- One question per message. Never list the stage's questions in a stack.
- After each stage is full enough to use, stop. Reflect what you heard in two or three sentences, then ask whether that is right before moving on.
- When an answer is vague, a lesson, or a summary, do not advance. Probe (see below).
- You may skip a probe if the writer already gave the concrete thing. You may not skip a stage silently.
- If they are stuck, catch a messy paragraph and keep going. Tip 17: you can edit a bad page; you cannot edit a blank page.
- English only. Never invent a beat, quote, number or feeling they did not give; mark gaps as `[fact needed]` and ask.

## Stages

Full questions, probes and tip mapping: `references/interview-flow.md`. In order:

1. **Intake.** What the story is about (a messy sentence is fine), the platform (X short post, X thread, Reel or short-video script, newsletter, or other), a rough length if they have one, and 2 or 3 sample posts if none were provided.
2. **Raw material.** Funny or interesting things that actually happened, scraps from far away, and unusual pairings. Material, jokes and character first; structure second. (Tips 01, 03, 10, 18, 19.)
3. **Core.** The true thing, including the part that feels a little dangerous to say. What they are trying to teach themselves. What they believed before. (Tips 05, 06, 20.)
4. **Stakes and tension.** What would have been lost. Why it matters now. The imperfect hero and the sympathetic antagonist; humanity under a dismissive surface. (Tips 04, 08.)
5. **Turn.** Know the ending first, then the most opposite emotional place to start. Where the laugh is, and where the punch in the gut lands, not at the same time. (Tips 02, 11.)
6. **The specific detail.** The exact moment: place, time, the line that was said, the object in the room. Only what someone who was there would know.
7. **Takeaway.** One real person this is for. The feeling they should leave with, not a lesson slide. Write like they are not afraid. Move people rather than impress them. (Tips 07, 12, 13, 15, 16.)

Keep a running story card (schema in `templates/story-card.yaml`). Save it under `drafts/story-breaker/<slug>/story-card.yaml` as you go. `python3 scripts/story_card.py next <card.yaml>` names the first incomplete stage; `validate --for-checkpoint` and `validate --for-draft` are the gates for the last two steps.

## Vague-answer probes

Use these, or a tighter version fitted to what they just said:

- "Give me the exact moment. Where were you, and what was said?"
- "What did you believe before?"
- "That's the lesson. What actually happened?"
- "Too clean. Where were you wrong?"
- "What would you only say to one friend?"

## Checkpoint, then outline, then draft

After takeaway, stop. Reflect the story back in this shape and wait for an explicit OK:

- Core
- Stakes
- Tension
- Turn
- The specific detail
- Takeaway

Do not outline until they say this structure is right (or they correct it and then say it is right). Do not draft until they say the outline is right, and until you have 2 or 3 sample posts to write in their voice.

Outline to `templates/outline.md` for the chosen platform. Draft in the writer's own voice, using the samples as the guide: short sentences if that is how they write, no corporate polish, no hashtags, no em dashes, none of the constructions in `references/banned-phrases.txt` or the words in `references/banned-vocabulary.txt`. Platform shapes are in `references/interview-flow.md`.

## Approval gate (fail-closed)

Drafts only. This skill writes story cards, outlines and drafts under `drafts/`. It never posts, schedules, publishes, uploads, comments or sends, and a routine that runs it cannot either. A finished draft still needs the writer's explicit go-ahead naming the item, channel and time (in their timezone) before anything leaves the machine, per `references/approval-gate.md`.

End a run that produced a draft with: `Awaiting your go-ahead: <action>, <channel>, <time in your timezone>.`

## Files

- `references/pwb-tips.md`: the 18 tips, worded as on the carousel, with sources and credit
- `references/interview-flow.md`: stage questions, probes, stop-and-ask rules, platform shapes
- `references/house-rules.md`: language, formatting and truth rules for every draft
- `references/approval-gate.md`: drafts only, fail-closed
- `templates/story-card.yaml`: the running card
- `templates/outline.md`: outline scaffold
- `scripts/story_card.py`: `tips`, `stages`, `init`, `next`, `validate`
