import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("shicui", ROOT / "skills/shicui/scripts/shicui.py")
shicui = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shicui)


class ShicuiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.index = shicui.prepare([ROOT / "examples/demo.srt"])
        self.plan = json.loads((ROOT / "examples/demo-plan.json").read_text(encoding="utf-8"))

    def test_report_and_installable_zip(self):
        self.plan["title"] = "<script>样例</script>"
        output = self.root / "output"
        result = shicui.build(self.index, self.plan, output)
        page = Path(result["report"]).read_text(encoding="utf-8")
        self.assertNotIn("<script>", page)
        self.assertIn("00:00:24.000–00:00:33.000", page)
        with ZipFile(result["skill"]) as archive:
            names = archive.namelist()
            self.assertEqual(len(names), 3)
            self.assertIn("video-quote-check/SKILL.md", names)
            self.assertIn("s1:4", archive.read("video-quote-check/references/evidence.md").decode())
        with self.assertRaises(FileExistsError):
            shicui.build(self.index, self.plan, output)

    def test_quote_cannot_move_to_wrong_timestamp(self):
        self.plan["methods"][0]["evidence"][0]["cue_id"] = "s1:5"
        output = self.root / "output"
        with self.assertRaisesRegex(ValueError, "原文不一致"):
            shicui.build(self.index, self.plan, output)
        self.assertFalse(output.exists())

    def test_lookup_exposes_context_and_preserves_hypothesis(self):
        match, = shicui.quote(self.index, None, "00:15", "s1")["matches"]
        self.assertEqual(match["id"], "s1:3")
        self.assertIn("不是我的实际统计", match["text"])
        self.assertEqual(len(match["context"]), 3)

    def test_cross_source_validation_and_untimed_data(self):
        local = self.root / "comparison.txt"
        local.write_text("核对证据后保留适用条件。\n", encoding="utf-8")
        index = shicui.prepare([ROOT / "examples/demo.srt", local])
        method = self.plan["methods"][0]
        method["kind"] = "跨素材综合"
        with self.assertRaisesRegex(ValueError, "两份素材"):
            shicui.build(index, self.plan, self.root / "too-few")
        method["evidence"].append({"cue_id": "s2:1", "quote": "保留适用条件"})
        result = shicui.build(index, self.plan, self.root / "accepted")
        self.assertEqual(result["source_count"], 2)
        self.assertIn("时间未提供", Path(result["report"]).read_text(encoding="utf-8"))

    def test_vtt_markup_and_cue_settings(self):
        local = self.root / "captions.vtt"
        local.write_text("WEBVTT\n\nNOTE example\n00:00.000 --> 00:01.000\nskip\n\n"
                         "00:02.000 --> 00:05.000 align:start\n<v 主播>保留 &amp; 核对</v>\n", encoding="utf-8")
        cue, = shicui.prepare([local])["sources"][0]["cues"]
        self.assertEqual(cue["text"], "保留 & 核对")
        self.assertEqual(cue["start"], "00:02.000")


if __name__ == "__main__":
    unittest.main()
