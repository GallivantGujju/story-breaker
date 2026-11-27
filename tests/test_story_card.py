import contextlib
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "scripts"))
import story_card  # noqa: E402

FX = HERE / "fixtures" / "sample-card.yaml"

# Allowed only as a copyright line or the README author credit.
# Marker strings are split so this test file does not itself contain them.
def _w(*parts):
    return "".join(parts)

ALLOWED_NAME = _w("Ank", "it Ruparel")
PRIVATE_MARKERS = [
    (re.compile(r"\b" + _w("Ank", "it") + r"\b", re.I), _w("Ank", "it")),
    (re.compile(r"\b" + _w("Wi", "nt") + r"\b", re.I), _w("Wi", "nt")),
    (re.compile(_w("galli", "vant"), re.I), _w("galli", "vant")),
    (re.compile(_w("marketing", "-os"), re.I), _w("marketing", "-os")),
    (re.compile(_w("/work", "space")), _w("/work", "space")),
]
SKIP_DIRS = {".git", "__pycache__", ".venv"}
TEXT_EXT = {".md", ".txt", ".yaml", ".yml", ".py", ".csv", ".json", ""}


def run(argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = story_card.main(argv)
    return code, buf.getvalue()


def iter_text_files():
    for p in HERE.rglob("*"):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix.lower() in TEXT_EXT or p.name in {"LICENSE", "VERSION"}:
            yield p


class TipInventoryTests(unittest.TestCase):
    def test_eighteen_tips_and_the_two_gaps(self):
        nums = list(story_card.TIPS)
        self.assertEqual(len(nums), 18)
        self.assertEqual(nums, [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20])
        self.assertNotIn(9, story_card.TIPS)
        self.assertNotIn(14, story_card.TIPS)

    def test_tips_file_matches_script(self):
        parsed = story_card.parse_tips_file()
        self.assertEqual(set(parsed), set(story_card.TIPS))
        for num, tip in story_card.TIPS.items():
            self.assertEqual(parsed[num]["text"], tip["text"], msg=f"tip {num} text drifted")
            self.assertEqual(parsed[num]["source"], tip["source"], msg=f"tip {num} source drifted")

    def test_every_tip_is_mapped_to_a_stage(self):
        mapped = []
        for stage in story_card.STAGES:
            mapped.extend(stage["tips"])
        self.assertEqual(sorted(mapped), sorted(story_card.TIPS))

    def test_source_credit_is_present(self):
        self.assertEqual(story_card.SOURCE_HANDLE, "@mymind")
        self.assertIn("2125636813142556966", story_card.SOURCE_URL)
        self.assertEqual(story_card.SOURCE_AUTHOR, "Phoebe Waller-Bridge")
        tips_md = (HERE / "references" / "pwb-tips.md").read_text(encoding="utf-8")
        self.assertIn(story_card.SOURCE_URL, tips_md)
        self.assertIn("@mymind", tips_md)
        self.assertIn("Phoebe Waller-Bridge", tips_md)
        self.assertIn("Tips 09 and 14 are not in the post", tips_md)


class StageTests(unittest.TestCase):
    def test_stage_order(self):
        ids = [s["id"] for s in story_card.STAGES]
        self.assertEqual(ids, [
            "intake", "raw_material", "core", "stakes", "turn",
            "specific_detail", "takeaway", "checkpoint", "outline", "draft",
        ])

    def test_each_interview_stage_has_questions(self):
        for stage in story_card.STAGES:
            if stage["id"] in {"outline", "draft"}:
                continue
            self.assertGreaterEqual(len(stage["example_questions"]), 1, stage["id"])

    def test_platforms(self):
        self.assertEqual(
            story_card.PLATFORMS,
            ("x_short_post", "x_thread", "reel_script", "newsletter", "other"),
        )

    def test_probes_cover_the_skill_list(self):
        for needed in (
            "Give me the exact moment. Where were you, and what was said?",
            "What did you believe before?",
        ):
            self.assertIn(needed, story_card.PROBES)


class CardCommandTests(unittest.TestCase):
    def test_init_matches_template(self):
        code, out = run(["init"])
        self.assertEqual(code, 0)
        template = (HERE / "templates" / "story-card.yaml").read_text(encoding="utf-8")
        self.assertEqual(out, template)
        self.assertIn("x_short_post | x_thread | reel_script | newsletter | other", out)

    def test_init_can_write_a_file(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        code, out = run(["init", "--out", str(dest)])
        self.assertEqual(code, 0)
        self.assertTrue(dest.exists())
        self.assertEqual(dest.read_text(encoding="utf-8"), (HERE / "templates" / "story-card.yaml").read_text())

    def test_empty_card_next_is_intake(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        run(["init", "--out", str(dest)])
        code, out = run(["next", str(dest)])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "intake")

    def test_sample_card_is_complete(self):
        code, out = run(["next", str(FX)])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), "complete")
        code, out = run(["validate", "--for-checkpoint", str(FX)])
        self.assertEqual(code, 0, out)
        code, out = run(["validate", "--for-draft", str(FX)])
        self.assertEqual(code, 0, out)

    def test_checkpoint_rejected_when_core_missing(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        dest.write_text(FX.read_text(encoding="utf-8").replace(
            "truth: We love to name a space as sacred so we don't have to notice we are still hungry and still performing.",
            "truth: ",
        ), encoding="utf-8")
        code, out = run(["validate", "--for-checkpoint", str(dest)])
        self.assertEqual(code, 1)
        self.assertIn("core", out)

    def test_draft_rejected_without_checkpoint(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        dest.write_text(FX.read_text(encoding="utf-8").replace(
            "checkpoint_ok: true",
            "checkpoint_ok: false",
        ), encoding="utf-8")
        code, out = run(["validate", "--for-draft", str(dest)])
        self.assertEqual(code, 1)
        self.assertIn("checkpoint", out)
        code, out = run(["next", str(dest)])
        self.assertEqual(out.strip(), "checkpoint")

    def test_draft_rejected_without_voice_samples(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        text = FX.read_text(encoding="utf-8")
        text = text.replace(
            "voice_samples:\n"
            "  - \"I keep walking into rooms that were designed to impress me, and leaving hungry.\"\n"
            "  - \"The line sounded wise until I heard myself repeat it.\"\n"
            "  - \"We called it a process. It was a queue.\"\n",
            "voice_samples: []\n",
        )
        dest.write_text(text, encoding="utf-8")
        code, out = run(["validate", "--for-draft", str(dest)])
        self.assertEqual(code, 1)
        self.assertIn("voice samples", out)

    def test_bad_platform_is_rejected(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        dest.write_text(FX.read_text(encoding="utf-8").replace(
            "platform: x_short_post",
            "platform: linkedin",
        ), encoding="utf-8")
        code, out = run(["validate", str(dest)])
        self.assertEqual(code, 1)
        self.assertIn("linkedin", out)

    def test_other_platform_needs_a_name(self):
        dest = Path(tempfile.mkdtemp()) / "card.yaml"
        dest.write_text(FX.read_text(encoding="utf-8").replace(
            "platform: x_short_post",
            "platform: other",
        ), encoding="utf-8")
        code, out = run(["validate", "--for-checkpoint", str(dest)])
        self.assertEqual(code, 1)
        self.assertIn("platform_other", out)
        dest.write_text(dest.read_text(encoding="utf-8").replace(
            'platform_other: ""',
            "platform_other: spoken keynote",
        ), encoding="utf-8")
        code, out = run(["validate", "--for-checkpoint", str(dest)])
        self.assertEqual(code, 0, out)

    def test_tips_and_stages_commands_print_credit(self):
        code, out = run(["tips"])
        self.assertEqual(code, 0)
        self.assertIn("@mymind", out)
        self.assertIn("2125636813142556966", out)
        self.assertIn("Start with writing funny and interesting things", out)
        code, out = run(["stages"])
        self.assertEqual(code, 0)
        self.assertIn("one question at a time", out)
        self.assertIn("Give me the exact moment", out)
        self.assertIn("Paste 2 or 3 posts", out)


class SkillDocTests(unittest.TestCase):
    def test_skill_md_keeps_the_interview_rules(self):
        text = (HERE / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Approval gate (fail-closed)", text)
        self.assertIn("One question per message", text)
        self.assertIn("https://x.com/mymind/status/2125636813142556966", text)
        self.assertIn("Give me the exact moment", text)
        self.assertIn("What did you believe before?", text)
        self.assertIn("never posts", text.lower())
        self.assertIn("writer's own voice", text)
        self.assertIn("2 or 3 sample posts", text)

    def test_package_has_no_private_references(self):
        problems = []
        for path in iter_text_files():
            rel = path.relative_to(HERE).as_posix()
            if rel.startswith("tests/"):
                continue
            for i, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                for rx, label in PRIVATE_MARKERS:
                    for m in rx.finditer(line):
                        if label == _w("Ank", "it") and ALLOWED_NAME in line:
                            if rel == "LICENSE" or rel == "README.md":
                                continue
                        problems.append(f"{rel}:{i}: {label}")
        self.assertEqual(problems, [], msg="private references:\n" + "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
