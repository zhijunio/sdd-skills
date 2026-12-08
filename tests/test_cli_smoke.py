import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "skills/deep-recon/scripts"))
sys.path.insert(0, str(ROOT / "scripts"))
import frontmatter  # noqa: E402
import check_repo  # noqa: E402


class CliSmokeTests(unittest.TestCase):
    def run_script(self, relative_path, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / relative_path), *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_repo_check(self):
        result = self.run_script("scripts/check_repo.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(json.loads(result.stdout)["ok"])

    def test_repo_check_rejects_bad_fixture(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "skills" / "demo"
            (skill / "agents").mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: demo\n---\n\n[x](missing.md)\n", encoding="utf-8")
            (skill / "agents" / "openai.yaml").write_text(
                "interface:\n  display_name: demo\n  short_description: demo\n  default_prompt: use $missing\n"
                "policy:\n  allow_implicit_invocation: true\n",
                encoding="utf-8",
            )
            (root / "docs").mkdir()
            (root / "docs" / "PRD.md").write_text(
                "---\ntype: product-prd\nstatus: approved\napproval: approved\n---\n",
                encoding="utf-8",
            )
            errors = check_repo.check(root)
            self.assertTrue(any("missing link target" in error for error in errors))
            self.assertTrue(any("unknown skill $missing" in error for error in errors))
            self.assertTrue(any("status/approval are not allowed" in error for error in errors))

    def test_repo_check_rejects_link_outside_root(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "skills" / "demo"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: demo\n---\n\n[x](../../../outside.md)\n", encoding="utf-8")
            (skill / "agents").mkdir()
            (skill / "agents" / "openai.yaml").write_text(
                "interface:\n  display_name: demo\n  short_description: demo\n  default_prompt: use $demo\n"
                "policy:\n  allow_implicit_invocation: true\n",
                encoding="utf-8",
            )
            self.assertTrue(any("escapes repository root" in error for error in check_repo.check(root)))

    def test_route_table_parser_ignores_inline_skill_mentions(self):
        path = ROOT / "skills" / "sdd-route" / "SKILL.md"
        self.assertNotIn("tdd", check_repo.route_table_entries(path))

    def test_repo_check_rejects_route_document_drift(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("sdd-route", "next"):
                skill = root / "skills" / name
                (skill / "agents").mkdir(parents=True)
                (skill / "SKILL.md").write_text(
                    "---\nname: " + name + "\n---\n"
                    + ("\n<!-- workflow-routes:start -->\n| 意图 | 路由 |\n| --- | --- |\n| x | `next` |\n<!-- workflow-routes:end -->\n" if name == "sdd-route" else ""),
                    encoding="utf-8",
                )
                (skill / "agents" / "openai.yaml").write_text(
                    "interface:\n  display_name: demo\n  short_description: demo\n  default_prompt: demo\n"
                    "policy:\n  allow_implicit_invocation: true\n",
                    encoding="utf-8",
                )
            (root / "scripts").mkdir()
            (root / "scripts" / "workflow_routes.json").write_text(
                json.dumps({
                    "main": ["sdd-route", "next"], "methods": [], "sidecars": {},
                    "entrypoints": ["sdd-route"], "route_table": ["sdd-route"],
                    "forward": {"sdd-route": ["next"], "next": []},
                }),
                encoding="utf-8",
            )
            errors = check_repo.check(root)
            self.assertTrue(any("route table differs" in error for error in errors))

    def test_research_slug(self):
        result = self.run_script(
            "skills/deep-recon/scripts/recon_kit.py",
            "slug",
            "支付流程",
            "--type",
            "technical",
            "--date",
            "2026-12-08",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["folder"], "research-支付流程")

    def test_frontmatter_round_trip_and_rejects_malformed_input(self):
        encoded = frontmatter.dump({"status": "approved", "title": "支付流程"})
        fields, body = frontmatter.split(encoded + "正文")
        self.assertEqual(frontmatter.load(fields), {"status": "approved", "title": "支付流程"})
        self.assertEqual(body, "正文")
        with self.assertRaises(ValueError):
            frontmatter.load("status")

    def test_research_citation_check_rejects_dangling_reference(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "report.md"
            report.write_text("正文 [1]", encoding="utf-8")
            result = self.run_script(
                "skills/deep-recon/scripts/recon_kit.py",
                "citations",
                str(report),
            )
            self.assertEqual(result.returncode, 1)
            self.assertEqual(json.loads(result.stdout)["dangling_markers"], [1])

    def test_cli_help(self):
        for script in (
            "skills/brainstorming/scripts/brain.py",
            "skills/draft-critique/scripts/pick_methods.py",
            "skills/deep-recon/scripts/recon_kit.py",
        ):
            with self.subTest(script=script):
                result = self.run_script(script, "--help")
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_party_memory_rejects_path_escape(self):
        with tempfile.TemporaryDirectory() as directory:
            result = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "remember",
                "--dir",
                directory,
                "--party",
                "../outside",
                "--text",
                "blocked",
            )
            self.assertEqual(result.returncode, 2)

    def test_party_memory_parallel_append(self):
        with tempfile.TemporaryDirectory() as directory:
            processes = [
                subprocess.Popen(
                    [
                        sys.executable,
                        str(ROOT / "skills/party-mode/scripts/party_memory.py"),
                        "remember",
                        "--dir",
                        directory,
                        "--party",
                        "smoke",
                        "--text",
                        f"entry-{index}",
                    ],
                    cwd=ROOT,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                )
                for index in range(8)
            ]
            results = [process.communicate() for process in processes]
            self.assertTrue(all(process.returncode == 0 for process in processes), results)
            recall = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "recall",
                "--dir",
                directory,
                "--party",
                "smoke",
            )
            self.assertEqual(recall.returncode, 0, recall.stderr)
            self.assertEqual(json.loads(recall.stdout)["entries"], 8)


if __name__ == "__main__":
    unittest.main()
