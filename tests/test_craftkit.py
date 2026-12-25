#!/usr/bin/env python3
"""Self-tests for scripts/craftkit.py.

Run with:  python3 -m unittest discover -s tests -v

Each test builds a throwaway fixture repository in a temporary directory, points
CRAFTKIT_ROOT at it, and asserts that the checker reports the problem it is
supposed to report. The gate in CI is only trustworthy if these pass.
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "craftkit.py"
sys.path.insert(0, str(REPO / "scripts"))

import craftkit  # noqa: E402  (import after sys.path tweak)

ENTRY = {
    "id": "sample-tool",
    "category": "engineering",
    "zh": "示例工具",
    "observed_version": "1.2.3",
    "upstream": "https://example.com/sample-tool",
    "method": "release",
    "package_or_selection": "sample-tool",
    "status": "recommended",
    "notes": "fixture",
}

SKILL = {
    "name": "sample-skill",
    "upstream_url": "https://example.com/skills",
    "commit": "0" * 40,
    "repo_subpath": "skills/sample-skill",
}

README_TEMPLATE = """# Fixture

## English

### 01. Purpose

Text.

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [sample-tool](https://example.com/sample-tool) | 1.2.3 | recommended |

See the [inventory](#07-tool-inventory--具体清单--v15-105-entries).

## 简体中文

### 01. 项目目的

文字。

| Tool | Observed version / 记录版本 | Selection / 选型 |
|---|---|---|
| [sample-tool](https://example.com/sample-tool) | 1.2.3 | recommended |

见[清单](#07-tool-inventory--具体清单--v15-105-entries)。

## 07. Tool Inventory / 具体清单 — v1.5 (105 entries)

<!-- catalog-table:begin -->
<!-- catalog-table:end -->

## Baseline / 验证基线

Operator-reported.
"""

INVENTORY_TEMPLATE = """# Skill inventory

<!-- skill-inventory:begin -->
<!-- skill-inventory:end -->
"""


class FixtureCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "skills").mkdir()
        self.write("catalog.json", json.dumps({
            "schema_version": 1,
            "catalog_version": "1.5",
            "entries": [dict(ENTRY)],
        }, ensure_ascii=False, indent=2))
        self.write("skills/manifest.json", json.dumps(
            {"total": 1, "skills": [dict(SKILL)]}, ensure_ascii=False, indent=2))
        self.write("skills/inventory.md", INVENTORY_TEMPLATE)
        self.write("README.md", README_TEMPLATE)
        self.run_cli("build")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    # -- helpers ---------------------------------------------------------
    def write(self, relative: str, content: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def read(self, relative: str) -> str:
        return (self.root / relative).read_text(encoding="utf-8")

    def bind_paths(self) -> None:
        """Point the checker at the fixture. In-process, so coverage sees it."""
        craftkit.ROOT = self.root
        craftkit.README = self.root / "README.md"
        craftkit.CATALOG = self.root / "catalog.json"
        craftkit.MANIFEST = self.root / "skills" / "manifest.json"
        craftkit.INVENTORY = self.root / "skills" / "inventory.md"
        craftkit.ALLOWLIST = self.root / "scripts" / "link-allowlist.json"
        craftkit.PIN_SOURCES = self.root / "scripts" / "pin-sources.json"

    def run_cli(self, command: str):
        self.bind_paths()
        buffer = io.StringIO()
        argv = sys.argv
        sys.argv = ["craftkit.py", command]
        try:
            with contextlib.redirect_stdout(buffer):
                code = craftkit.main()
        finally:
            sys.argv = argv
        return SimpleNamespace(returncode=code, stdout=buffer.getvalue(), stderr="")

    def run_cli_subprocess(self, command: str) -> subprocess.CompletedProcess:
        env = dict(os.environ, CRAFTKIT_ROOT=str(self.root))
        env.pop("GITHUB_TOKEN", None)
        env.pop("GH_TOKEN", None)
        return subprocess.run(
            [sys.executable, str(SCRIPT), command],
            capture_output=True, text=True, env=env, timeout=120,
        )

    def set_catalog(self, mutate) -> None:
        data = json.loads(self.read("catalog.json"))
        mutate(data)
        self.write("catalog.json", json.dumps(data, ensure_ascii=False, indent=2))

    def assert_check_fails(self, needle: str) -> None:
        result = self.run_cli("check")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(needle, result.stdout, result.stdout + result.stderr)


class CleanFixture(FixtureCase):
    def test_generated_fixture_passes(self):
        result = self.run_cli("check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("check: ok", result.stdout)

    def test_build_is_idempotent(self):
        before_readme = self.read("README.md")
        before_inventory = self.read("skills/inventory.md")
        self.run_cli("build")
        self.assertEqual(before_readme, self.read("README.md"))
        self.assertEqual(before_inventory, self.read("skills/inventory.md"))

    def test_cli_entrypoint_runs_out_of_process(self):
        result = self.run_cli_subprocess("check")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr + result.stderr)
        self.assertIn("check: ok", result.stdout)

    def test_build_fills_markers(self):
        readme = self.read("README.md")
        self.assertIn("| [sample-tool](https://example.com/sample-tool) | 示例工具 | 1.2.3 | recommended |", readme)
        inventory = self.read("skills/inventory.md")
        self.assertIn("| sample-skill | `skills/sample-skill` |", inventory)


class CatalogRules(FixtureCase):
    def test_duplicate_id(self):
        self.set_catalog(lambda d: d["entries"].append(dict(ENTRY)))
        self.assert_check_fails("duplicate id 'sample-tool'")

    def test_unknown_status(self):
        self.set_catalog(lambda d: d["entries"][0].update(status="preferred"))
        self.assert_check_fails("unknown status 'preferred'")

    def test_unknown_category(self):
        self.set_catalog(lambda d: d["entries"][0].update(category="misc"))
        self.assert_check_fails("unknown category 'misc'")

    def test_entry_without_upstream_must_be_marked_internal(self):
        self.set_catalog(lambda d: d["entries"][0].update(upstream=""))
        self.assert_check_fails("has no upstream")
        # Marking it internal is accepted, but the rendered table has to be rebuilt
        # first: the old row still carried a link.
        self.set_catalog(lambda d: d["entries"][0].update(visibility="internal"))
        self.assert_check_fails("STALE README.md")
        self.run_cli("build")
        self.assertEqual(self.run_cli("check").returncode, 0)
        self.assertIn("sample-tool (`internal`)", self.read("README.md"))

    def test_non_url_upstream_rejected(self):
        self.set_catalog(lambda d: d["entries"][0].update(upstream="example.com/x"))
        self.assert_check_fails("not an http(s) URL")


class GeneratedTables(FixtureCase):
    def test_hand_edited_version_is_stale(self):
        readme = self.read("README.md").replace("| 1.2.3 | recommended |", "| 9.9.9 | recommended |")
        self.write("README.md", readme)
        self.assert_check_fails("STALE README.md")

    def test_hand_edited_inventory_is_stale(self):
        inventory = self.read("skills/inventory.md").replace("`skills/sample-skill`", "`skills/other`")
        self.write("skills/inventory.md", inventory)
        self.assert_check_fails("STALE skills/inventory.md")


class AnchorsAndParity(FixtureCase):
    def test_dead_anchor(self):
        readme = self.read("README.md").replace(
            "## 07. Tool Inventory / 具体清单 — v1.5 (105 entries)", "## 07. Inventory")
        self.write("README.md", readme)
        self.assert_check_fails("dead anchor")

    def test_missing_relative_file(self):
        readme = self.read("README.md").replace("## Baseline / 验证基线", "[x](docs/missing.md)\n\n## Baseline / 验证基线")
        self.write("README.md", readme)
        self.assert_check_fails("missing file target 'docs/missing.md'")

    def test_bilingual_row_mismatch(self):
        readme = self.read("README.md").replace(
            "见[清单](#07-tool-inventory--具体清单--v15-105-entries)。",
            "| extra | row | here |\n|---|---|---|\n| extra | row | here |\n\n见[清单](#07-tool-inventory--具体清单--v15-105-entries)。")
        self.write("README.md", readme)
        self.assert_check_fails("row count differs")

    def test_missing_chinese_section(self):
        readme = self.read("README.md").replace("## 简体中文", "## Chinese")
        self.write("README.md", readme)
        self.assert_check_fails("missing '## English' or '## 简体中文'")

    def test_slug_matches_github(self):
        self.assertEqual(
            craftkit.slugify("07. Tool Inventory / 具体清单 — v1.5 (105 entries)"),
            "07-tool-inventory--具体清单--v15-105-entries",
        )
        self.assertEqual(craftkit.slugify("## not a heading"), "not-a-heading")
        self.assertEqual(craftkit.slugify("简体中文"), "简体中文")


class ManifestRules(FixtureCase):
    def test_total_mismatch(self):
        data = json.loads(self.read("skills/manifest.json"))
        data["total"] = 2
        self.write("skills/manifest.json", json.dumps(data, ensure_ascii=False, indent=2))
        self.assert_check_fails("!= 1 skills")

    def test_duplicate_skill_name(self):
        data = json.loads(self.read("skills/manifest.json"))
        data["skills"].append(dict(SKILL))
        data["total"] = 2
        self.write("skills/manifest.json", json.dumps(data, ensure_ascii=False, indent=2))
        self.assert_check_fails("duplicate skill 'sample-skill'")

    def test_bad_commit(self):
        data = json.loads(self.read("skills/manifest.json"))
        data["skills"][0]["commit"] = "abc123"
        self.write("skills/manifest.json", json.dumps(data, ensure_ascii=False, indent=2))
        self.assert_check_fails("not a 40-character sha")


class LinkHealth(FixtureCase):
    """The link job must fail on real breakage and tolerate declared blocks."""

    def setUp(self):
        super().setUp()
        self.bind_paths()
        (self.root / "scripts").mkdir(exist_ok=True)

    def write_allowlist(self, pattern, reason="test"):
        self.write("scripts/link-allowlist.json", json.dumps(
            {"allow": [{"pattern": pattern, "reason": reason}]}))

    def test_broken_link_fails_the_job(self):
        self.write_allowlist("^$")
        with mock.patch.object(craftkit, "probe", side_effect=lambda u: (u, 404)), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            code = craftkit.cmd_links(fail_on_new=True)
        self.assertEqual(code, 1)
        self.assertIn("BROKEN 404", out.getvalue())

    def test_allowlisted_block_is_reported_but_tolerated(self):
        self.write_allowlist(r"^https://example\.com/")
        with mock.patch.object(craftkit, "probe", side_effect=lambda u: (u, 403)), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            code = craftkit.cmd_links(fail_on_new=True)
        self.assertEqual(code, 0)
        self.assertIn("ALLOW 403", out.getvalue())


class PinResolution(FixtureCase):

    def test_github_tags_use_version_order_not_tag_order(self):
        tags = [{"name": "llvmorg-24-init"}, {"name": "llvmorg-23.1.10"},
                {"name": "llvmorg-23.1.8"}]
        with mock.patch.object(craftkit, "probe_json", return_value=tags):
            resolved = craftkit.latest_github_tags("llvm/llvm-project", None,
                                                   r"llvmorg-(\d+\.\d+\.\d+)$")
        self.assertEqual(resolved, ("23.1.10", "github-tags"))

    def test_unity_package_resolver(self):
        with mock.patch.object(craftkit, "probe_json",
                               return_value={"dist-tags": {"latest": "1.4.6"}}):
            self.assertEqual(craftkit.latest_unity_package("com.unity.test-framework"),
                             ("1.4.6", "unity-package"))

    def test_release_pattern_extracts_version(self):
        with mock.patch.object(craftkit, "probe_json",
                               return_value={"tag_name": "8.6.2.26112614"}):
            self.assertEqual(craftkit.latest_github_release("renpy/renpy", None,
                                                            r"^(\d+\.\d+\.\d+)"),
                             ("8.6.2", "github-release"))

    def test_write_only_touches_package_manager_and_release_values(self):
        self.set_catalog(lambda d: d["entries"][0].update(
            {"method": "npm", "observed_version": "1.0.0"}))
        self.run_cli("build")
        answers = {
            "sample-tool": ("2.0.0", "npm"),
        }
        with mock.patch.object(craftkit, "resolve_latest",
                               side_effect=lambda e, t, r=None: answers.get(
                                   e["id"], (None, "manual"))), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            code = craftkit.cmd_pins(write=True, strict=False)
        self.assertEqual(code, 0)
        self.assertIn("updated 1 pin", out.getvalue())
        data = json.loads(self.read("catalog.json"))
        self.assertEqual(data["entries"][0]["observed_version"], "2.0.0")

    def test_manual_source_is_never_written(self):
        spec = {"sources": {"sample-tool": {"kind": "manual", "reason": "no endpoint"}}}
        self.write("scripts/pin-sources.json", json.dumps(spec))
        with mock.patch.object(craftkit, "resolve_latest",
                               return_value=(None, "manual")), \
                contextlib.redirect_stdout(io.StringIO()):
            craftkit.cmd_pins(write=True, strict=False)
        data = json.loads(self.read("catalog.json"))
        self.assertEqual(data["entries"][0]["observed_version"], "1.2.3")


class VersionNormalisation(unittest.TestCase):
    def test_vendor_prefixes_are_stripped(self):
        for raw, expected in [
            ("sox-14.4.2", "14.4.2"),
            ("release-1.37.0", "1.37.0"),
            ("rust-v0.180.0", "0.180.0"),
            ("v1.2.3", "1.2.3"),
            ("Unpinned", None),
            (None, None),
        ]:
            self.assertEqual(craftkit.normalize_version(raw), expected, raw)


if __name__ == "__main__":
    unittest.main()
