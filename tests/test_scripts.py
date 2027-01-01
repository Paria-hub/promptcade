"""Tests for the two scripts and the Makefile templates. Run: python -m unittest discover -s tests"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))

from check_promptcade import check_brain_refs, check_bullets  # noqa: E402


def put(path: Path, text: str, encoding: str = "utf-8") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding=encoding)


class TempDirCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)


class ArchGraphTest(TempDirCase):
    def run_graph(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / "scripts/arch_graph.py"), str(self.dir), *args],
            capture_output=True, text=True, check=True,
        )

    def links(self, mermaid):
        """Edges of the Mermaid output, as (label, label) pairs."""
        nodes = re.findall(r'^  (\w+)\["(.*)"\]$', mermaid, re.M)
        labels = dict(nodes)
        self.assertEqual(len(labels), len(nodes), "duplicate node id:\n" + mermaid)
        self.assertNotIn("end", labels, "reserved node id")
        return {(labels[a], labels[b]) for a, b in re.findall(r"^  (\w+) --> (\w+)$", mermaid, re.M)}

    def test_unreal_internal_edges_ignore_comments(self):
        put(self.dir / "Source/Braise/Braise.Build.cs",
            'PublicDependencyModuleNames.AddRange(new string[] { "Core", "Engine" });\n')
        put(self.dir / "Source/BraiseUI/BraiseUI.Build.cs",
            'PrivateDependencyModuleNames.Add("Braise");\n// PublicDependencyModuleNames.Add("FakeCommented");\n')
        data = json.loads(self.run_graph("--internal-only", "--format", "json").stdout)
        self.assertEqual(data["edges"],
                         [{"from": "BraiseUI", "to": "Braise", "source": "Source/BraiseUI/BraiseUI.Build.cs"}])
        mermaid = self.run_graph("--internal-only").stdout
        self.assertEqual(self.links(mermaid), {("BraiseUI", "Braise")})
        self.assertNotIn("FakeCommented", mermaid)

    def test_unreal_short_array_and_list_forms(self):
        put(self.dir / "G.Build.cs",
            'PublicDependencyModuleNames.AddRange(new[] { "Core" });\n'
            'PrivateDependencyModuleNames.AddRange(new List<string> { "Slate" });\n')
        self.assertEqual(self.links(self.run_graph().stdout), {("G", "Core"), ("G", "Slate")})

    def test_asmdef_with_bom_is_read_and_invalid_one_is_reported(self):
        put(self.dir / "Bom.asmdef", '{"name":"Game.Bom"}', "utf-8-sig")
        put(self.dir / "Bad.asmdef", "{oops")
        result = self.run_graph()
        self.assertIn("Game.Bom", result.stdout)
        self.assertIn("Bad.asmdef", result.stderr)

    def test_guid_references_are_resolved_or_reported(self):
        put(self.dir / "Core.asmdef", '{"name":"Game.Core"}')
        put(self.dir / "Core.asmdef.meta", "fileFormatVersion: 2\nguid: abc123\n")
        put(self.dir / "UI.asmdef", '{"name":"Game.UI","references":["GUID:abc123","GUID:dead"]}')
        result = self.run_graph()
        self.assertEqual(self.links(result.stdout), {("Game.UI", "Game.Core")})
        self.assertIn("GUID:dead", result.stderr)
        self.assertNotIn("abc123", result.stderr)

    def test_node_ids_are_unique_and_not_reserved(self):
        put(self.dir / "a.asmdef", '{"name":"Game.UI"}')
        put(self.dir / "b.asmdef", '{"name":"Game_UI","references":["Game.UI","end"]}')
        self.assertEqual(self.links(self.run_graph().stdout),
                         {("Game_UI", "Game.UI"), ("Game_UI", "end")})


class CheckerTest(TempDirCase):
    def test_brain_ref_must_name_a_whole_title(self):
        put(self.dir / "04-a.md", "## Combat (melee)\n## Son : mixage\n## Feu, eau\n")
        put(self.dir / "15-cerveau.md", "04 › Combat\n04 › Son\n04 › Feu, eau ; x\n04 › Com\n")
        errors = []
        check_brain_refs(self.dir, self.dir, "T", errors)
        self.assertEqual(len(errors), 1, errors)
        self.assertTrue(errors[0].endswith("Com"), errors)

    def test_keyword_moved_to_another_section_is_reported(self):
        put(self.dir / "fr.md", "## A\n- x\n- y\n## B\n")
        put(self.dir / "en.md", "## A\n- x\n## B\n- y\n")
        errors = []
        check_bullets(self.dir / "fr.md", self.dir / "en.md", errors)
        self.assertEqual(len(errors), 2, errors)


@unittest.skipUnless(shutil.which("make") and shutil.which("sh"), "needs make and sh")
class MakefileTemplateTest(TempDirCase):
    def test_check_works_under_parallel_make(self):
        for rel in ("references/23-modeles-architecture.md", "references/en/23-modeles-architecture.md"):
            with self.subTest(rel):
                block = re.search(r"```make\s*\n(.*?)```", (ROOT / rel).read_text(encoding="utf-8"), re.DOTALL)
                self.assertIsNotNone(block, "Makefile block missing")
                # Same dependency graph, with the real commands swapped for shell stubs.
                makefile = (block.group(1)
                            .replace("$(PS) [Tools/build.ps1]", "sh build.sh")
                            .replace("$(PS) [Tools/test.ps1]", "sh test.sh")
                            .replace("ruff check [Tools]", "sh lint.sh"))
                put(self.dir / "Makefile", makefile)
                put(self.dir / "build.sh", "sleep 0.4; echo ok > built.stamp\n")
                put(self.dir / "test.sh", "test -f built.stamp\n")
                put(self.dir / "lint.sh", "exit 0\n")
                (self.dir / "built.stamp").unlink(missing_ok=True)
                result = subprocess.run(["make", "-j3", "check"], cwd=self.dir, capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
