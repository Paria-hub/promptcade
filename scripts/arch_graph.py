#!/usr/bin/env python3
"""
Read-only architecture dependency graph generator for Promptcade (zero dependencies).

Parses ONLY proven module dependencies declared in:
  - Unreal Engine: *.Build.cs (Public/Private/DynamicallyLoadedModuleNames)
  - Unity: *.asmdef (name, references)

Outputs a Mermaid flowchart or JSON so ARCHITECTURE.md never relies on guessed edges.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git",
    "node_modules",
    "Binaries",
    "Intermediate",
    "Saved",
    "DerivedDataCache",
    "Library",
    "Temp",
    "Logs",
    "Build",
    "__pycache__",
}

BUILD_CS_LIST_RE = re.compile(
    r"\b(?:PublicDependencyModuleNames|PrivateDependencyModuleNames|DynamicallyLoadedModuleNames)"
    r"\s*\.\s*(?:AddRange\s*\(\s*new\s*(?:(?:string\s*)?\[\s*\]|List\s*<\s*string\s*>\s*(?:\(\s*\))?)\s*\{([^}]*)\}|Add\s*\(\s*\"([^\"]+)\"\s*\))",
    re.DOTALL,
)
QUOTED_STR_RE = re.compile(r'"([^"]+)"')
COMMENT_BLOCK_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
COMMENT_LINE_RE = re.compile(r"//[^\n]*")


def strip_cs_comments(text: str) -> str:
    text = COMMENT_BLOCK_RE.sub("", text)
    return COMMENT_LINE_RE.sub("", text)


def parse_unreal_build_cs(path: Path, root: Path) -> tuple[str, list[str], str]:
    module = path.name[:-len(".Build.cs")] if path.name.endswith(".Build.cs") else path.stem
    raw = strip_cs_comments(path.read_text(encoding="utf-8", errors="replace"))
    deps: list[str] = []
    for m in BUILD_CS_LIST_RE.finditer(raw):
        if m.group(1) is not None:
            deps.extend(QUOTED_STR_RE.findall(m.group(1)))
        elif m.group(2) is not None:
            deps.append(m.group(2))
    rel = path.relative_to(root).as_posix()
    return module, sorted(set(deps)), rel


def parse_unity_asmdef(path: Path, root: Path) -> tuple[str, list[str], str] | None:
    try:
        # utf-8-sig: Windows editors may save a BOM, which json rejects.
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        data = None
    if not isinstance(data, dict):
        print(f"Warning: unreadable asmdef skipped: {path.relative_to(root).as_posix()}", file=sys.stderr)
        return None
    module = str(data.get("name") or path.stem).strip()
    refs_raw = data.get("references")
    deps: list[str] = []
    if isinstance(refs_raw, list):
        for r in refs_raw:
            if isinstance(r, str) and r.strip():
                deps.append(r.strip())
    rel = path.relative_to(root).as_posix()
    return module, sorted(set(deps)), rel


def asmdef_guid(path: Path) -> str | None:
    """GUID that Unity stores next to the asmdef, in its .meta file."""
    try:
        text = path.with_name(path.name + ".meta").read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        return None
    m = re.search(r"^guid:\s*(\w+)", text, re.MULTILINE)
    return m.group(1) if m else None


def add_module(modules: dict[str, dict], mod: str, engine: str, rel: str, deps: list[str]) -> str:
    key = mod
    if key in modules:
        print(
            f"Warning: duplicate module name '{mod}' ({modules[key]['source']} vs {rel}); keeping both.",
            file=sys.stderr,
        )
        key = f"{mod} ({rel})"
    modules[key] = {"engine": engine, "source": rel, "deps": deps}
    return key


def scan_project(root: Path, internal_only: bool = False) -> dict:
    modules: dict[str, dict] = {}
    guids: dict[str, str] = {}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        dp = Path(dirpath)
        for name in sorted(filenames):
            fp = dp / name
            if name.endswith(".Build.cs"):
                mod, deps, rel = parse_unreal_build_cs(fp, root)
                add_module(modules, mod, "unreal", rel, deps)
            elif name.endswith(".asmdef"):
                parsed = parse_unity_asmdef(fp, root)
                if parsed is not None:
                    mod, deps, rel = parsed
                    key = add_module(modules, mod, "unity", rel, deps)
                    guid = asmdef_guid(fp)
                    if guid:
                        guids["GUID:" + guid] = key

    for info in modules.values():
        resolved = set()
        for dep in info["deps"]:
            if not dep.startswith("GUID:"):
                resolved.add(dep)
            elif dep in guids:
                resolved.add(guids[dep])
            else:
                print(f"Warning: unknown {dep} in {info['source']}", file=sys.stderr)
        info["deps"] = sorted(resolved)

    internal_names = set(modules.keys())
    edges: list[dict] = []
    for mod in sorted(modules.keys()):
        for dep in modules[mod]["deps"]:
            if internal_only and dep not in internal_names:
                continue
            edges.append({"from": mod, "to": dep, "source": modules[mod]["source"]})

    return {
        "root": str(root),
        "module_count": len(modules),
        "modules": {k: modules[k] for k in sorted(modules.keys())},
        "edges": edges,
    }


def escape_mermaid_label(name: str) -> str:
    return name.replace("\r", " ").replace("\n", " ").replace('"', "&quot;")


def to_mermaid(report: dict) -> str:
    lines = ["flowchart TD"]
    if not report["modules"]:
        lines.append('  empty["No *.Build.cs or *.asmdef files found"]')
        return "\n".join(lines)

    # Numbered ids: names like "Game.UI"/"Game_UI" or "end" would collide or break Mermaid.
    ids: dict[str, str] = {}
    for mod in sorted(report["modules"].keys()):
        ids[mod] = f"m{len(ids)}"
        lines.append(f'  {ids[mod]}["{escape_mermaid_label(mod)}"]')
    for edge in report["edges"]:
        dst = edge["to"]
        if dst not in ids:
            ids[dst] = f"m{len(ids)}"
            lines.append(f'  {ids[dst]}["{escape_mermaid_label(dst)}"]')
        lines.append(f"  {ids[edge['from']]} --> {ids[dst]}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a proven Mermaid/JSON dependency graph from *.Build.cs or *.asmdef.")
    parser.add_argument("path", help="Project root directory (read-only).")
    parser.add_argument("--format", choices=("mermaid", "json"), default="mermaid")
    parser.add_argument("--internal-only", action="store_true", help="Keep only edges targeting modules defined inside the project.")
    args = parser.parse_args(argv)

    root = Path(args.path).resolve()
    if not root.is_dir():
        print(f"Error: directory not found: {root}", file=sys.stderr)
        return 1

    report = scan_project(root, internal_only=args.internal_only)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(to_mermaid(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
