#!/usr/bin/env python3
"""
Static consistency checker for Promptcade (zero external dependencies).

Checks:
1. Every numbered file in references/ has an exact counterpart in references/en/ (and vice versa).
2. Level-2 (## ) heading counts match between every FR/EN pair.
3. Relative Markdown links in README.md, README.fr.md, SKILL.md and references/**/*.md resolve.
4. Each section of a FR/EN pair has the same number of "- " lines.
5. Numbered section references in 15-cerveau.md (FR & EN, e.g. "04 › Title") match an existing ## heading.
6. The Makefile template in 23-modeles-architecture.md (FR & EN) keeps "test: build" and "check: lint test"
   with real tabs on recipe lines.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#([^)]*))?\)")
REF_RE = re.compile(r"\b(\d{2})\s*›\s*([^|\n,;·)]+)")
H2_RE = re.compile(r"^##\s+(.+?)\s*$")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$")
MAKE_BLOCK_RE = re.compile(r"```make\s*\n(.*?)```", re.DOTALL)


def heading_slug(text: str) -> str:
    s = text.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.UNICODE)
    return re.sub(r"\s+", "-", s).strip("-")


def extract_heading_slugs(path: Path) -> set[str]:
    in_fence = False
    slugs: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            slugs.add(heading_slug(m.group(1)))
    return slugs


def extract_h2(path: Path) -> list[str]:
    in_fence = False
    headings: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = H2_RE.match(line)
        if m:
            headings.append(m.group(1).strip())
    return headings


def check_links(root: Path, files: list[Path], errors: list[str]) -> int:
    checked = 0
    slug_cache: dict[Path, set[str]] = {}
    for md in files:
        in_fence = False
        for line_no, line in enumerate(md.read_text(encoding="utf-8").splitlines(), start=1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in LINK_RE.finditer(line):
                target = m.group(1).strip()
                anchor = m.group(2).strip() if m.group(2) else ""
                if (
                    not target
                    or target.startswith(("http://", "https://", "mailto:", "file://"))
                    or "{" in target
                    or "[" in target
                ):
                    continue
                resolved = (md.parent / target).resolve()
                checked += 1
                if not resolved.exists():
                    errors.append(f"BROKEN_LINK {md.relative_to(root)}:{line_no} -> {target}")
                elif anchor and resolved.suffix.lower() == ".md":
                    slugs = slug_cache.get(resolved)
                    if slugs is None:
                        slugs = extract_heading_slugs(resolved)
                        slug_cache[resolved] = slugs
                    if anchor.lower() not in slugs:
                        errors.append(
                            f"BROKEN_ANCHOR {md.relative_to(root)}:{line_no} -> {target}#{anchor}"
                        )
    return checked


def ref_matches(heading: str, section: str, rest: str) -> bool:
    """Does a brain reference point at this heading? All arguments are lowercase.

    section is the text captured by REF_RE, which stops at a comma; rest is the whole
    line from there, so that a title containing a comma can still be matched in full.
    """
    if rest.startswith(heading) and re.match(r"\s*([|;,.·)(]|$)", rest[len(heading):]):
        return True
    # A shorter reference is fine only before a trailing note: "(…)", ": …" or "/ …"
    return section == heading or bool(re.match(re.escape(section) + r"\s*[(:/]", heading))


def check_brain_refs(root: Path, ref_dir: Path, label: str, errors: list[str]) -> int:
    brain = ref_dir / "15-cerveau.md"
    if not brain.exists():
        errors.append(f"MISSING_BRAIN {label}: {brain}")
        return 0

    headings_by_num: dict[str, set[str]] = {}
    for p in sorted(ref_dir.glob("[0-9][0-9]-*.md")):
        num = p.name[:2]
        headings_by_num[num] = {h.lower() for h in extract_h2(p)}

    checked = 0
    for line_no, line in enumerate(brain.read_text(encoding="utf-8").splitlines(), start=1):
        for m in REF_RE.finditer(line):
            num = m.group(1)
            sec = m.group(2).strip().rstrip(".").strip()
            # Drop parenthetical hints
            sec_clean = sec.split(" (")[0].strip()
            checked += 1
            known = headings_by_num.get(num, set())
            if not known:
                errors.append(f"BAD_REF_FILE {label} {brain.relative_to(root)}:{line_no} -> {num}")
                continue
            rest = line[m.start(2):].lower()
            if not any(ref_matches(h, sec_clean.lower(), rest) for h in known):
                errors.append(
                    f"BAD_REF_HEADING {label} {brain.relative_to(root)}:{line_no} -> {num} › {sec_clean}"
                )
    return checked


def bullet_counts(path: Path) -> list[int]:
    """Number of "- " lines before the first ## heading, then in each section."""
    in_fence = False
    counts = [0]
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
        elif not in_fence and H2_RE.match(line):
            counts.append(0)
        elif not in_fence and line.startswith("- "):
            counts[-1] += 1
    return counts


def check_bullets(fr: Path, en: Path, errors: list[str]) -> None:
    # A different section count is already reported as H2_COUNT_MISMATCH.
    for section, (a, b) in enumerate(zip(bullet_counts(fr), bullet_counts(en))):
        if a != b:
            errors.append(f"BULLET_COUNT_MISMATCH {fr.name} section {section}: FR={a} EN={b}")


def check_makefile_template(root: Path, path: Path, errors: list[str]) -> None:
    if not path.exists():
        errors.append(f"MISSING_FILE {path.relative_to(root)}")
        return
    text = path.read_text(encoding="utf-8")
    m = MAKE_BLOCK_RE.search(text)
    if not m:
        errors.append(f"MISSING_MAKEFILE_BLOCK {path.relative_to(root)}")
        return
    block = m.group(1)
    has_test_dep = False
    has_check_dep = False
    # Check actual non-comment target lines and recipe tabs
    in_target = False
    for line in block.splitlines():
        if line.lstrip().startswith("#"):
            continue
        if not line.strip():
            in_target = False
            continue
        rule = re.match(r"^([a-zA-Z0-9_.-]+)\s*:\s*(.*)$", line)
        if rule:
            in_target = True
            target_name, deps_part = rule.group(1), rule.group(2)
            deps = deps_part.split("#", 1)[0].split()
            if target_name == "test" and "build" in deps:
                has_test_dep = True
            if target_name == "check" and "lint" in deps and "test" in deps:
                has_check_dep = True
            continue
        if in_target and line.startswith(" ") and not line.startswith("\t"):
            errors.append(f"MAKEFILE_SPACE_INDENT {path.relative_to(root)}: {line!r}")
    if not has_test_dep:
        errors.append(f"MAKEFILE_MISSING_DEP {path.relative_to(root)}: expected 'test: build'")
    if not has_check_dep:
        errors.append(f"MAKEFILE_MISSING_CHECK {path.relative_to(root)}: expected 'check: lint test'")


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    fr_dir = root / "references"
    en_dir = fr_dir / "en"
    errors: list[str] = []

    fr_files = sorted(p.name for p in fr_dir.glob("[0-9][0-9]-*.md"))
    en_files = sorted(p.name for p in en_dir.glob("[0-9][0-9]-*.md"))

    if fr_files != en_files:
        only_fr = sorted(set(fr_files) - set(en_files))
        only_en = sorted(set(en_files) - set(fr_files))
        if only_fr:
            errors.append(f"PAIR_MISSING_EN {only_fr}")
        if only_en:
            errors.append(f"PAIR_MISSING_FR {only_en}")

    total_h2 = 0
    for name in sorted(set(fr_files) & set(en_files)):
        fr_h2 = extract_h2(fr_dir / name)
        en_h2 = extract_h2(en_dir / name)
        total_h2 += len(fr_h2)
        if len(fr_h2) != len(en_h2):
            errors.append(f"H2_COUNT_MISMATCH {name}: FR={len(fr_h2)} EN={len(en_h2)}")
        check_bullets(fr_dir / name, en_dir / name, errors)

    md_files = [
        p
        for p in [root / "README.md", root / "README.fr.md", root / "SKILL.md"]
        if p.exists()
    ]
    md_files.extend(sorted(fr_dir.glob("[0-9][0-9]-*.md")))
    md_files.extend(sorted(en_dir.glob("[0-9][0-9]-*.md")))
    links_checked = check_links(root, md_files, errors)

    fr_refs = check_brain_refs(root, fr_dir, "FR", errors)
    en_refs = check_brain_refs(root, en_dir, "EN", errors)

    check_makefile_template(root, fr_dir / "23-modeles-architecture.md", errors)
    check_makefile_template(root, en_dir / "23-modeles-architecture.md", errors)

    print(
        f"Checked: {len(fr_files)} FR/EN pairs, {total_h2} H2 headings/lang, "
        f"{links_checked} local links, {fr_refs} FR / {en_refs} EN brain refs."
    )
    if errors:
        print(f"FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("OK: all Promptcade checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
