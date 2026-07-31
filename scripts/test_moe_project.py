#!/usr/bin/env python3
"""Deterministic smoke tests for the MOE project scaffolder."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def sample_manifest() -> dict:
    return {
        "project_name": "field-guide",
        "display_name": "Field Guide",
        "description": "Route field research tasks to focused experts.",
        "author": "Example Author",
        "license": "MIT",
        "experts": [
            {
                "id": "intake",
                "name": "Intake",
                "description": "Structure raw research questions.",
                "triggers": ["new study", "research question"],
                "deliverables": ["research brief"],
            },
            {
                "id": "analysis",
                "name": "Analysis",
                "description": "Analyze collected evidence.",
                "triggers": ["analyze evidence", "findings"],
                "deliverables": ["findings", "limitations"],
            },
            {
                "id": "review",
                "name": "Review",
                "description": "Review a completed report.",
                "triggers": ["review report", "quality check"],
                "deliverables": ["findings", "priority fixes"],
            },
        ],
        "sources": [],
    }


class ScaffoldTest(unittest.TestCase):
    def test_scaffold_and_validate(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps(sample_manifest()), encoding="utf-8")
            subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS / "init_moe_project.py"),
                    "--manifest",
                    str(manifest),
                    "--output",
                    str(root),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            project = root / "field-guide"
            result = subprocess.run(
                [sys.executable, str(SCRIPTS / "validate_moe_project.py"), str(project)],
                check=False,
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertTrue((project / "skills" / "field-guide" / "SKILL.md").is_file())
            self.assertTrue((project / "skills" / "field-guide-review" / "SKILL.md").is_file())

    def test_refuses_overwrite(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps(sample_manifest()), encoding="utf-8")
            command = [
                sys.executable,
                str(SCRIPTS / "init_moe_project.py"),
                "--manifest",
                str(manifest),
                "--output",
                str(root),
            ]
            subprocess.run(command, check=True, capture_output=True)
            result = subprocess.run(command, check=False, capture_output=True)
            self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
