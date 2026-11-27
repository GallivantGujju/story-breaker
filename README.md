# Story breaker

An interview skill that helps you break or find a story, one question at a time, then drafts it in your own voice. It never posts.

The method is built from [18 writing tips from Phoebe Waller-Bridge](https://x.com/mymind/status/2125636813142556966), collected by [@mymind](https://x.com/mymind) from her interviews and talks. The tips are quoted, with sources, in `references/pwb-tips.md`.

Written by Ankit Ruparel. MIT licence; see [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md).

## What it does

You bring a messy incident. The skill interviews you through a short set of stages: intake, raw material, core, stakes and tension, the turn, the specific detail, and the takeaway. After each stage it stops and checks it heard you. Then it reflects the story structure back and waits for your OK before it outlines, and waits again before it drafts.

Platforms: an X short post or thread, a Reel or short-video script, a newsletter, or another format you name.

Drafts follow a tight house style (English only, no hashtags, no em dashes, no formula phrases). If you have not given 2 or 3 sample posts, it asks for them at intake and writes in that voice. It does not invent a persona, and it does not invent beats you did not give.

## Sample exchange

> I have a story but I don't know how to tell it.

What's the story, even if it's messy?

> I watched someone call an airport lounge a temple, then queue for a dry pastry. I queued too.

Where is this going: an X short post, an X thread, a Reel or short-video script, a newsletter, or something else?

> A short X post.

Paste 2 or 3 posts (or short pieces) that sound like you, so I can draft in your voice.

The interview continues, one question at a time. After the last stage it reflects the story back and waits:

> Here's the story as I have it. Tell me what to change before I outline.
>
> Core: we name a space as sacred so we don't have to notice we are still hungry.
> Stakes: I would have kept using that soft language myself.
> Tension: I laughed at her, then I queued for the same pastry.
> Turn: I felt clever, then I was in the same queue.
> The specific detail: the croissant under a yellow heat lamp, edge already curling.
> Takeaway: a small, useful shame, and a laugh at both of us.

Only after you say that structure is right does it outline. Only after you say the outline is right does it draft. The draft stays a draft until you give an explicit go-ahead naming the item, the channel, and the time.

## Install

This repo is the skill folder. `SKILL.md` sits at the root, which is what Claude Skills expect.

### Claude (claude.ai)

- **Skills upload.** If your plan can add Skills, upload this folder (or a zip of it) as a skill named `story-breaker`. `SKILL.md` must be at the folder root.
- **Projects.** Add the files to a Project. In the project instructions, write: `Follow SKILL.md. Interview me one question at a time. Drafts only; never post.`

### Claude Code

Copy or clone this repository into your skills directory:

```bash
mkdir -p ~/.claude/skills
cp -R /path/to/story-breaker ~/.claude/skills/story-breaker
```

The skill is loaded from `~/.claude/skills/story-breaker/SKILL.md`. Start a new session after you install it, then ask it to break a story.

### Cursor

Clone or copy the repo into your project (or add `SKILL.md` and the `references/` folder). In the chat, say: `Follow the story-breaker skill in this repo.` You can also attach `SKILL.md` as a rule and point it at `references/interview-flow.md`.

### ChatGPT

Create a Project (or a custom GPT) and upload `SKILL.md` plus the files in `references/` and `templates/`. In the instructions, write: `Follow SKILL.md. Interview me one question at a time. Drafts only; never post.` You can also paste `SKILL.md` and `references/interview-flow.md` at the start of a chat and say the same thing.

## Helper script

Optional. Python 3.10+ with PyYAML (`pip install -r requirements.txt`):

```bash
python3 scripts/story_card.py tips
python3 scripts/story_card.py stages
python3 scripts/story_card.py init --out drafts/story-breaker/my-story/story-card.yaml
python3 scripts/story_card.py next drafts/story-breaker/my-story/story-card.yaml
python3 scripts/story_card.py validate --for-checkpoint drafts/story-breaker/my-story/story-card.yaml
python3 scripts/story_card.py validate --for-draft drafts/story-breaker/my-story/story-card.yaml
python3 -m unittest discover -s tests -v
```

The interview itself is run by the model. The script only keeps the 18 tips, the stage order and the story card honest.

## Credits

- Tips: Phoebe Waller-Bridge, as compiled by @mymind, https://x.com/mymind/status/2125636813142556966
- House rules, approval gate and banned lists: portions adapted from ericosiu/ai-marketing-skills, Copyright (c) 2026 Single Grain, MIT. See [NOTICE.md](NOTICE.md).
