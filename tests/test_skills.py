"""Smoke tests for berkeley-ga plugin structure and references."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class PluginStructureTests(unittest.TestCase):
    def test_manifests_exist_and_align(self) -> None:
        plugin = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        mp = json.loads(
            (ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8")
        )
        gem = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))

        self.assertEqual(plugin["name"], "berkeley-ga")
        self.assertEqual(mp["name"], plugin["name"])
        self.assertEqual(mp["plugins"][0]["name"], plugin["name"])
        self.assertEqual(gem["name"], plugin["name"])
        self.assertEqual(plugin["version"], mp["metadata"]["version"])
        self.assertEqual(plugin["version"], mp["plugins"][0]["version"])
        self.assertEqual(plugin["version"], gem["version"])
        self.assertTrue((ROOT / plugin["logo"]).is_file())
        self.assertTrue((ROOT / gem["contextFileName"]).is_file())

    def test_skills_and_references_exist(self) -> None:
        expected_files = [
            "skills/ga-funding-proposal/SKILL.md",
            "skills/ga-funding-proposal/references/2026-27-funding-guide.md",
            "skills/ga-funding-proposal/references/funding-schedule.md",
            "skills/ga-funding-proposal/references/funding-proposal-template.md",
            "skills/ga-funding-proposal/references/lessons-learned.md",
            "skills/club-reimbursement-prep/SKILL.md",
            "skills/club-reimbursement-prep/references/reimbursement-guidelines.md",
            "skills/club-reimbursement-prep/references/officer-finance-guide.md",
            "REIMBURSEMENT_GUIDELINES.md",
            "OFFICER_FINANCE_GUIDE.md",
            "rules/AGENTS.md",
        ]
        for rel in expected_files:
            with self.subTest(path=rel):
                self.assertTrue((ROOT / rel).is_file(), f"Missing {rel}")

    def test_misc_vs_ga_rule_documented(self) -> None:
        rules = (ROOT / "rules" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("MISC", rules)
        self.assertIn("alcohol", rules.lower())
        officer_guide = (ROOT / "OFFICER_FINANCE_GUIDE.md").read_text(encoding="utf-8")
        self.assertIn("MISC", officer_guide)
        self.assertIn("Alcohol", officer_guide)


if __name__ == "__main__":
    unittest.main()
