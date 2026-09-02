from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = (
    ROOT
    / "skills"
    / "ya-direct-statistics"
    / "scripts"
    / "check_official_docs.py"
)
SPEC = importlib.util.spec_from_file_location("check_official_docs", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)


class PackageTests(unittest.TestCase):
    def test_official_urls_are_unique_and_https(self) -> None:
        self.assertEqual(len(MODULE.URLS), len(set(MODULE.URLS)))
        self.assertGreaterEqual(len(MODULE.URLS), 10)
        self.assertTrue(
            all(
                url.startswith("https://yandex.ru/support/direct/ru/statistics/")
                for url in MODULE.URLS
            )
        )

    def test_skill_entrypoint_routes_every_reference(self) -> None:
        text = (
            ROOT / "skills" / "ya-direct-statistics" / "SKILL.md"
        ).read_text(encoding="utf-8")
        for name in (
            "report-builder.md",
            "report-library.md",
            "filters-and-fields.md",
            "browser-safety.md",
            "official-sources.md",
        ):
            self.assertIn(name, text)

    def test_mutation_boundaries_are_present(self) -> None:
        text = (
            ROOT / "skills" / "ya-direct-statistics" / "SKILL.md"
        ).read_text(encoding="utf-8")
        self.assertIn("explicit authorization", text)
        self.assertIn("negative keywords", text)
        self.assertIn("blocking placements", text)


if __name__ == "__main__":
    unittest.main()
