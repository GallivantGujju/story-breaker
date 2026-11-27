#!/usr/bin/env python3
"""Story-breaker helpers: tips, stages, an empty card, and validation gates.

  python3 scripts/story_card.py tips
  python3 scripts/story_card.py stages
  python3 scripts/story_card.py init [--out path]
  python3 scripts/story_card.py next <card.yaml>
  python3 scripts/story_card.py validate [--for-checkpoint|--for-draft] <card.yaml>

Never posts or schedules. The interview itself is run by the agent; this script
keeps the 18 tips, the stage order and the story card honest.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
TIPS_FILE = SKILL / "references" / "pwb-tips.md"
TEMPLATE = SKILL / "templates" / "story-card.yaml"

SOURCE_URL = "https://x.com/mymind/status/2125636813142556966"
SOURCE_HANDLE = "@mymind"
SOURCE_AUTHOR = "Phoebe Waller-Bridge"

# Worded as on the carousel, sentence case, straight apostrophes, no em dashes.
# Numbers 09 and 14 are absent from the source post; do not add them.
TIPS: dict[int, dict[str, str]] = {
    1: {
        "text": "Start with writing funny and interesting things that happened in your life and then weave them into a dramatic story.",
        "source": "BAFTA TV sessions",
    },
    2: {
        "text": "Disarm the audience with comedy, then punch them in the gut with drama when they least expect it.",
        "source": "BAFTA TV sessions",
    },
    3: {
        "text": "Sometimes you have to go looking for inspiration by going far away from what you're writing.",
        "source": "BAFTA TV sessions",
    },
    4: {
        "text": "Create sympathetic antagonists and imperfect heroes.",
        "source": "BAFTA TV sessions",
    },
    5: {
        "text": "Teach your characters what you're trying to teach yourself.",
        "source": "BAFTA TV sessions",
    },
    6: {
        "text": "If your writing feels dangerously truthful, you're going in the right direction.",
        "source": "BAFTA TV sessions",
    },
    7: {
        "text": "You're allowed to bore your friends and family, but to bore your audience is unforgivable.",
        "source": "Vogue, 2017",
    },
    8: {
        "text": "Build a lot of humanity within your character if their attitude seems dismissive on the outside.",
        "source": "BAFTA TV sessions",
    },
    10: {
        "text": "Material first, jokes first, character first. Structure second.",
        "source": "BBC Radio 6 Music, with Lauren Laverne, 2019",
    },
    11: {
        "text": "Know your ending, then go as far away from that ending emotionally as you possibly can.",
        "source": "BBC Radio 6 Music, with Lauren Laverne, 2019",
    },
    12: {
        "text": "Write like you're not afraid.",
        "source": "Golden Globes press room",
    },
    13: {
        "text": "Move people rather than impress people.",
        "source": "BBC Radio 6 Music, with Lauren Laverne, 2019",
    },
    15: {
        "text": "Find one friend that you love and care about and write it for that person.",
        "source": "Golden Globes press room",
    },
    16: {
        "text": "Don't try to impress an audience that doesn't even exist yet.",
        "source": "BBC Radio 6 Music, with Lauren Laverne, 2019",
    },
    17: {
        "text": "You may not write well every day, but you can always edit a bad page. You can't edit a blank page.",
        "source": "BBC Radio 6 Music and BAFTA TV sessions",
    },
    18: {
        "text": "If you put two things together that shouldn't be together, something interesting happens.",
        "source": "BBC Radio 6 Music, with Lauren Laverne, 2019",
    },
    19: {
        "text": "Write scenes, jokes and ideas on post-it notes, put them on a wall, and find the story through unusual pairings.",
        "source": "BBC Radio 6 Music, with Lauren Laverne, 2019",
    },
    20: {
        "text": "Everything I write has a degree of truth.",
        "source": "BBC Radio 6 Music and BAFTA TV sessions",
    },
}

PLATFORMS = ("x_short_post", "x_thread", "reel_script", "newsletter", "other")

# tip 17 applies to the whole interview (blank-page rule), not one stage.
STAGES: list[dict] = [
    {
        "id": "intake",
        "title": "Intake",
        "tips": [],
        "required": [("platform",), ("intake", "topic")],
        "example_questions": [
            "What's the story, even if it's messy?",
            "Where is this going: an X short post, an X thread, a Reel or short-video script, a newsletter, or something else?",
            "Paste 2 or 3 posts (or short pieces) that sound like you, so I can draft in your voice.",
        ],
    },
    {
        "id": "raw_material",
        "title": "Raw material",
        "tips": [1, 3, 10, 18, 19],
        "required": [("raw_material", "incident"), ("raw_material", "pairing")],
        "example_questions": [
            "What's the funny or interesting thing that actually happened? The incident, not the lesson.",
            "What other scrap wants to sit next to it, even something from far away, that shouldn't obviously belong?",
        ],
    },
    {
        "id": "core",
        "title": "Core",
        "tips": [5, 6, 20],
        "required": [("core", "truth"), ("core", "believed_before")],
        "example_questions": [
            "What's the true thing in this, including the part you'd slightly rather not say out loud?",
            "What did you believe before this happened?",
        ],
    },
    {
        "id": "stakes",
        "title": "Stakes and tension",
        "tips": [4, 8],
        "required": [("stakes", "if_it_went_the_other_way"), ("stakes", "tension")],
        "example_questions": [
            "What would have been lost if this had gone the other way? Why does it matter now?",
            "Who or what was in the way, and what was reasonable about their side?",
        ],
    },
    {
        "id": "turn",
        "title": "Turn",
        "tips": [2, 11],
        "required": [("turn", "ending"), ("turn", "gut_punch")],
        "example_questions": [
            "How does this end? We need the ending before we place the start.",
            "Where is the laugh, and where is the punch in the gut? They shouldn't arrive together.",
        ],
    },
    {
        "id": "specific_detail",
        "title": "The specific detail",
        "tips": [],
        "required": [("specific_detail", "moment")],
        "example_questions": [
            "What's the one concrete detail only someone who was there would know?",
            "The exact line that was said, the object in the room, the time of day. Pick the one that still sits in your body.",
        ],
    },
    {
        "id": "takeaway",
        "title": "Takeaway",
        "tips": [7, 12, 13, 15, 16],
        "required": [("takeaway", "written_for"), ("takeaway", "feeling_left_with")],
        "example_questions": [
            "Who is the one person this is for? A real friend you love and care about, not a notional audience.",
            "What feeling should they leave with? Not the lesson you'd put on a slide.",
        ],
    },
    {
        "id": "checkpoint",
        "title": "Checkpoint",
        "tips": [],
        "required": [],
        "example_questions": [
            "Here's the story as I have it. Tell me what to change before I outline.",
        ],
    },
    {
        "id": "outline",
        "title": "Outline",
        "tips": [],
        "required": [("outline",)],
        "example_questions": [],
    },
    {
        "id": "draft",
        "title": "Draft",
        "tips": [17],
        "required": [("draft_path",)],
        "example_questions": [],
    },
]

PROBES = [
    "Give me the exact moment. Where were you, and what was said?",
    "What did you believe before?",
    "That's the lesson. What actually happened?",
    "Too clean. Where were you wrong?",
    "What would you only say to one friend?",
]

TIP_HEAD = re.compile(r"^## Tip (\d+)\s*$")


def filled(value) -> bool:
    if value is None or value is False:
        return False
    if isinstance(value, list):
        return any(filled(v) for v in value)
    return str(value).strip() not in ("", "false")


def dig(card: dict, path: tuple[str, ...]):
    cur = card
    for key in path:
        if not isinstance(cur, dict):
            return None
        cur = cur.get(key)
    return cur


def load_card(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a YAML mapping")
    return data


def parse_tips_file(path: Path = TIPS_FILE) -> dict[int, dict[str, str]]:
    text = path.read_text(encoding="utf-8")
    found: dict[int, dict[str, str]] = {}
    current = None
    body: list[str] = []
    source = ""
    def commit():
        nonlocal current, body, source
        if current is None:
            return
        found[current] = {
            "text": " ".join(line.strip() for line in body if line.strip()),
            "source": source,
        }
        current, body, source = None, [], ""
    for line in text.splitlines():
        m = TIP_HEAD.match(line)
        if m:
            commit()
            current = int(m.group(1))
            continue
        if current is None:
            continue
        if line.startswith("Source:"):
            source = line.split(":", 1)[1].strip()
        elif line.startswith("#"):
            commit()
        else:
            body.append(line)
    commit()
    return found


def stage_complete(card: dict, stage: dict, *, for_checkpoint: bool = False) -> bool:
    if stage["id"] == "checkpoint":
        return bool(card.get("checkpoint_ok")) is True or card.get("checkpoint_ok") is True
    if for_checkpoint and stage["id"] in {"outline", "draft", "checkpoint"}:
        return True
    return all(filled(dig(card, path)) for path in stage["required"])


def first_incomplete(card: dict, *, for_checkpoint: bool = False, for_draft: bool = False) -> str | None:
    for stage in STAGES:
        if for_checkpoint and stage["id"] in {"checkpoint", "outline", "draft"}:
            continue
        if for_draft and stage["id"] == "draft":
            continue
        if not stage_complete(card, stage, for_checkpoint=for_checkpoint):
            return stage["id"]
    if for_draft and not (card.get("checkpoint_ok") is True):
        return "checkpoint"
    return None


def voice_sample_count(card: dict) -> int:
    samples = card.get("voice_samples") or []
    if isinstance(samples, str):
        samples = [samples]
    return sum(1 for s in samples if filled(s))


def validate_card(card: dict, *, for_checkpoint: bool = False, for_draft: bool = False) -> list[str]:
    errors = []
    platform = (card.get("platform") or "").strip()
    if platform and platform not in PLATFORMS:
        errors.append(f"platform {platform!r} is not one of: {', '.join(PLATFORMS)}")
    if platform == "other" and not filled(card.get("platform_other")):
        errors.append("platform is 'other' but platform_other is empty")
    if for_draft:
        missing = first_incomplete(card, for_draft=True)
        if missing:
            errors.append(f"cannot draft yet; first incomplete stage is {missing}")
        if not filled(card.get("outline")):
            errors.append("outline is empty")
        if voice_sample_count(card) < 2:
            errors.append("need at least 2 voice samples before drafting")
    elif for_checkpoint:
        missing = first_incomplete(card, for_checkpoint=True)
        if missing:
            errors.append(f"cannot checkpoint yet; first incomplete stage is {missing}")
    return errors


def cmd_tips(_args) -> int:
    print(f"18 tips on writing from {SOURCE_AUTHOR}")
    print(f"Compiled by {SOURCE_HANDLE}: {SOURCE_URL}")
    print()
    for num, tip in TIPS.items():
        print(f"Tip {num:02d}")
        print(tip["text"])
        print(f"Source: {tip['source']}")
        print()
    return 0


def cmd_stages(_args) -> int:
    print("Interview stages (one question at a time; stop-and-ask after each):")
    print()
    for i, stage in enumerate(STAGES):
        tips = ", ".join(f"{n:02d}" for n in stage["tips"]) or "process"
        print(f"{i}. {stage['title']} [{stage['id']}] (tips: {tips})")
        for q in stage["example_questions"]:
            print(f"   - {q}")
    print()
    print("Vague-answer probes:")
    for p in PROBES:
        print(f"   - {p}")
    return 0


def cmd_init(args) -> int:
    text = TEMPLATE.read_text(encoding="utf-8")
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(out)
    else:
        sys.stdout.write(text)
    return 0


def cmd_next(args) -> int:
    card = load_card(Path(args.card))
    nxt = first_incomplete(card)
    if nxt is None:
        print("complete")
        return 0
    print(nxt)
    return 0


def cmd_validate(args) -> int:
    card = load_card(Path(args.card))
    errors = validate_card(
        card,
        for_checkpoint=args.for_checkpoint,
        for_draft=args.for_draft,
    )
    if errors:
        for e in errors:
            print(f"FAIL {e}")
        return 1
    print("OK")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tips", help="print the 18 tips and the source credit")
    sub.add_parser("stages", help="print the interview stages and example questions")
    p_init = sub.add_parser("init", help="write an empty story card")
    p_init.add_argument("--out", help="path to write; default is stdout")
    p_next = sub.add_parser("next", help="print the first incomplete stage id")
    p_next.add_argument("card")
    p_val = sub.add_parser("validate", help="check a story card")
    p_val.add_argument("card")
    gate = p_val.add_mutually_exclusive_group()
    gate.add_argument("--for-checkpoint", action="store_true")
    gate.add_argument("--for-draft", action="store_true")
    args = ap.parse_args(argv)
    if args.cmd == "tips":
        return cmd_tips(args)
    if args.cmd == "stages":
        return cmd_stages(args)
    if args.cmd == "init":
        return cmd_init(args)
    if args.cmd == "next":
        return cmd_next(args)
    if args.cmd == "validate":
        return cmd_validate(args)
    return 2


if __name__ == "__main__":
    sys.exit(main())
