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
                "- [[Home]] - Entry point\n- [[Topics/Control Theory]] - Topic page\n",
                encoding="utf-8",
            )
            (wiki / "log.md").write_text(
                "## [2026-04-25] ingest | Initial source\n\nCreated seed pages.\n",
                encoding="utf-8",
            )
            (wiki / "Home.md").write_text(
                "See [[Topics/Control Theory]].\n",
                encoding="utf-8",
            )
            (wiki / "Topics").mkdir()
            (wiki / "Topics" / "Control Theory.md").write_text(
                "Linked from [[Home]].\n",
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
            (wiki / "index.md").write_text("- [[Home]] - Entry point\n", encoding="utf-8")
            (wiki / "log.md").write_text(
                "## [2026-04-25] query | Broken link check\n",
                encoding="utf-8",
            )
            (wiki / "Home.md").write_text("See [[Missing Page]].\n", encoding="utf-8")

            errors = wiki_check.validate(root)

        self.assertIn("wiki/Home.md links to missing page [[Missing Page]]", errors)

    def test_reports_pages_missing_from_index(self):
        wiki_check = load_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            (wiki / "index.md").write_text("- [[Home]] - Entry point\n", encoding="utf-8")
            (wiki / "log.md").write_text(
                "## [2026-04-25] lint | Index check\n",
                encoding="utf-8",
            )
            (wiki / "Home.md").write_text("Known page.\n", encoding="utf-8")
            (wiki / "Orphan.md").write_text("Not indexed.\n", encoding="utf-8")

            errors = wiki_check.validate(root)

        self.assertIn("wiki/Orphan.md is not listed in wiki/index.md", errors)

    def test_reports_invalid_log_entry_headings(self):
        wiki_check = load_module()

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wiki = root / "wiki"
            wiki.mkdir()
            (wiki / "index.md").write_text("- [[Home]] - Entry point\n", encoding="utf-8")
            (wiki / "log.md").write_text("## initial import\n", encoding="utf-8")
            (wiki / "Home.md").write_text("Known page.\n", encoding="utf-8")

            errors = wiki_check.validate(root)

        self.assertIn(
            "wiki/log.md heading must match: ## [YYYY-MM-DD] type | Title", errors
        )


if __name__ == "__main__":
    unittest.main()
