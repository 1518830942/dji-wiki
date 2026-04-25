import importlib.util
import tempfile
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "wiki_check.py"


def load_module():
    spec = importlib.util.spec_from_file_location("wiki_check", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class WikiCheckTests(unittest.TestCase):
    def test_valid_wiki_has_no_errors(self):
        wiki_check = load_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            (wiki / "index.md").write_text(
                "- [[Home]] - 入口\n- [[Topics/Control Theory]] - 主题页\n",
                encoding="utf-8",
            )
            (wiki / "log.md").write_text(
                "## [2026-04-25] ingest | 初始来源\n\n创建种子页面。\n",
                encoding="utf-8",
            )
            (wiki / "Home.md").write_text(
                "参见 [[Topics/Control Theory]]。\n",
                encoding="utf-8",
            )
            (wiki / "Topics").mkdir()
            (wiki / "Topics" / "Control Theory.md").write_text(
                "从 [[Home]] 链接。\n",
                encoding="utf-8",
            )

            errors = wiki_check.validate(root)

        self.assertEqual(errors, [])

    def test_reports_broken_wikilinks(self):
        wiki_check = load_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            (wiki / "index.md").write_text("- [[Home]] - 入口\n", encoding="utf-8")
            (wiki / "log.md").write_text(
                "## [2026-04-25] query | 断链检查\n",
                encoding="utf-8",
            )
            (wiki / "Home.md").write_text("参见 [[Missing Page]]。\n", encoding="utf-8")

            errors = wiki_check.validate(root)

        self.assertIn("wiki/Home.md 链接到不存在的页面 [[Missing Page]]", errors)

    def test_reports_pages_missing_from_index(self):
        wiki_check = load_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            (wiki / "index.md").write_text("- [[Home]] - 入口\n", encoding="utf-8")
            (wiki / "log.md").write_text(
                "## [2026-04-25] lint | 索引检查\n",
                encoding="utf-8",
            )
            (wiki / "Home.md").write_text("已知页面。\n", encoding="utf-8")
            (wiki / "Orphan.md").write_text("未编入索引。\n", encoding="utf-8")

            errors = wiki_check.validate(root)

        self.assertIn("wiki/Orphan.md 未列入 wiki/index.md", errors)

    def test_reports_invalid_log_entry_headings(self):
        wiki_check = load_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            (wiki / "index.md").write_text("- [[Home]] - 入口\n", encoding="utf-8")
            (wiki / "log.md").write_text("## 初始导入\n", encoding="utf-8")
            (wiki / "Home.md").write_text("已知页面。\n", encoding="utf-8")

            errors = wiki_check.validate(root)

        self.assertIn(
            "wiki/log.md 标题必须匹配格式：## [YYYY-MM-DD] type | Title", errors
        )


if __name__ == "__main__":
    unittest.main()
