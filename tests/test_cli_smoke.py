import json
import shutil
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
            encoding="utf-8",
            check=False,
        )

    def test_repo_check(self):
        result = self.run_script("scripts/check_repo.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue(json.loads(result.stdout)["ok"])

    def test_standalone_skills(self):
        for name in ("brainstorming", "technical-design"):
            with self.subTest(skill=name), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                shutil.copytree(ROOT / "skills" / name, root / "skills" / name)
                self.assertEqual(check_repo.check(root), [])

    def test_brainstorming_technique_lookup(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "skills" / "brainstorming"
            shutil.copytree(ROOT / "skills" / "brainstorming", skill)
            result = subprocess.run(
                [sys.executable, str(skill / "scripts" / "brain.py"), "show", "Five Whys"],
                cwd=root, capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Five Whys", result.stdout)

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
            errors = check_repo.check(root)
            self.assertTrue(any("missing link target" in error for error in errors))
            self.assertTrue(any("unknown skill $missing" in error for error in errors))

    def test_repo_check_rejects_agent_field_in_wrong_section(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "skills" / "demo"
            (skill / "agents").mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: demo\n---\n", encoding="utf-8")
            (skill / "agents" / "openai.yaml").write_text(
                "interface:\n  display_name: demo\n  short_description: demo\n"
                "  default_prompt: use $demo\n  allow_implicit_invocation: true\npolicy:\n",
                encoding="utf-8",
            )

            errors = check_repo.check(root)
            self.assertTrue(any("policy.allow_implicit_invocation" in error for error in errors))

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

    def test_research_citation_check_reports_invalid_utf8_without_traceback(self):
        with tempfile.TemporaryDirectory() as directory:
            report = Path(directory) / "report.md"
            report.write_bytes(b"\xff")
            result = self.run_script(
                "skills/deep-recon/scripts/recon_kit.py",
                "citations",
                str(report),
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn("error:", result.stderr)
            self.assertNotIn("Traceback", result.stderr)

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
                "--project-root",
                directory,
                "--party",
                "../outside",
                "--text",
                "blocked",
            )
            self.assertEqual(result.returncode, 2)

    def test_party_memory_rejects_directory_outside_project(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            outside = Path(directory) / "outside"
            result = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "remember",
                "--dir",
                str(outside),
                "--project-root",
                str(root),
                "--party",
                "smoke",
                "--text",
                "blocked",
            )
            self.assertEqual(result.returncode, 2)
            self.assertFalse(outside.exists())

            authorized = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "remember",
                "--dir",
                str(outside),
                "--project-root",
                str(root),
                "--allow-external",
                "--party",
                "smoke",
                "--text",
                "authorized",
            )
            self.assertEqual(authorized.returncode, 0, authorized.stderr)
            self.assertTrue((outside / "smoke" / "memory.md").is_file())

    def test_party_memory_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            outside = Path(directory) / "outside"
            outside.mkdir()
            docs = root / "docs"
            docs.mkdir()
            try:
                (docs / "memories").symlink_to(outside, target_is_directory=True)
            except (NotImplementedError, OSError) as exc:
                self.skipTest(f"directory symlinks are unavailable: {exc}")

            result = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "remember",
                "--dir",
                "docs/memories",
                "--project-root",
                str(root),
                "--party",
                "smoke",
                "--text",
                "blocked",
            )
            self.assertEqual(result.returncode, 2)
            self.assertFalse((outside / "smoke" / "memory.md").exists())

    def test_party_memory_recall_returns_saved_entries(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "project"
            root.mkdir()
            base_args = (
                "--dir",
                "docs/party-mode/memories",
                "--project-root",
                str(root),
                "--party",
                "smoke",
            )
            saved = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "remember",
                *base_args,
                "--text",
                "saved conclusion",
            )
            self.assertEqual(saved.returncode, 0, saved.stderr)

            recalled = self.run_script(
                "skills/party-mode/scripts/party_memory.py",
                "recall",
                *base_args,
            )
            self.assertEqual(recalled.returncode, 0, recalled.stderr)
            payload = json.loads(recalled.stdout)
            self.assertEqual(payload["entries"], 1)
            self.assertEqual(payload["memory"], "- saved conclusion\n")

    def test_party_mode_ignores_invalid_project_override_and_uses_builtin_config(self):
        with tempfile.TemporaryDirectory() as directory:
            invalid_config = Path(directory) / "parties.toml"
            for content in ("this = [not valid", 'settings = "wrong type"'):
                with self.subTest(content=content):
                    invalid_config.write_text(content, encoding="utf-8")
                    result = self.run_script(
                        "skills/party-mode/scripts/resolve_party.py",
                        "--skill-root",
                        str(ROOT / "skills/party-mode"),
                        "--project-root",
                        directory,
                        "--config",
                        str(invalid_config),
                    )

                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    payload = json.loads(result.stdout)
                    self.assertEqual(payload["party"]["id"], "general-roundtable")
                    self.assertIn(str(invalid_config), result.stderr)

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
                        "--project-root",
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
                    encoding="utf-8",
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
                "--project-root",
                directory,
                "--party",
                "smoke",
            )
            self.assertEqual(recall.returncode, 0, recall.stderr)
            self.assertEqual(json.loads(recall.stdout)["entries"], 8)


if __name__ == "__main__":
    unittest.main()
