import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / "scripts" / "workflow.py"


class WorkflowCliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(WORKFLOW), *map(str, args)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_transition_updates_state_and_preserves_body(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "S001-story.md"
            path.write_text("---\ntype: story\nid: S001\nstate: draft\n---\n\n正文\n", encoding="utf-8")
            result = self.run_cli("transition", path, "approved")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('"state": "approved"', result.stdout)
            self.assertEqual(
                path.read_text(encoding="utf-8"),
                "---\ntype: story\nid: S001\nstate: approved\n---\n\n正文\n",
            )

    def test_transition_rejects_invalid_transition_without_writing(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "S001-story.md"
            original = "---\ntype: story\nid: S001\nstate: done\n---\n\n正文\n"
            path.write_text(original, encoding="utf-8")
            result = self.run_cli("transition", path, "in-progress")
            self.assertEqual(result.returncode, 2)
            self.assertIn("invalid transition", result.stderr)
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_next_id_uses_maximum_existing_id(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "E001-first").mkdir()
            (root / "E003-third").mkdir()
            result = self.run_cli("next-id", "--root", root, "--prefix", "E")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["id"], "E004")

    def test_validate_rejects_duplicate_lifecycle_fields(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "PRD.md"
            path.write_text(
                "---\ntype: product-prd\nstate: approved\nstatus: approved\napproval: approved\n---\n",
                encoding="utf-8",
            )
            result = self.run_cli("validate", path)
            self.assertEqual(result.returncode, 1)
            self.assertIn("status/approval", result.stderr)

    def test_routes_command_accepts_repository_manifest(self):
        result = self.run_cli("routes")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["main"][-1], "sdd-implement")

    def test_routes_command_rejects_cycle(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest = Path(directory) / "routes.json"
            manifest.write_text(
                json.dumps(
                    {
                        "main": ["a", "b"],
                        "methods": [],
                        "sidecars": {},
                        "entrypoints": ["a"],
                        "forward": {"a": ["b"], "b": ["a"]},
                    }
                ),
                encoding="utf-8",
            )
            result = self.run_cli("routes", "--file", manifest)
            self.assertEqual(result.returncode, 1)
            self.assertIn("cycle", result.stderr)


if __name__ == "__main__":
    unittest.main()
