#!/usr/bin/env python3
"""Inventory C++ sources vs CMake coverage.

Buckets written under --out-dir:
  cmake_sources.txt      — explicit (non-GLOB) CMake sources = GATE
  glob_sources.txt       — GLOB/GLOB_RECURSE module sources (report)
  generated_sources.txt  — generated/** (report)
  test_sources.txt       — tests / *_test.cpp (report; cpp-build validates)
  orphan_sources.txt     — not covered by CMake (informational)
  inventory_summary.json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

SKIP_DIR_NAMES = {
    ".git", "build", "node_modules", "_deps", "build2", "archive", ".cache",
}

CPP_REF = re.compile(
    r"""(?:["']([^"']+\.cpp)["']|(?<![\w.])((?:\./)?(?:[\w./-]+/)?[\w.-]+\.cpp)(?![\w.]))"""
)
GLOB_FULL = re.compile(
    r"file\s*\(\s*GLOB(?:_RECURSE)?\s+\w+\s+[\"'][^\"']*\.cpp", re.I
)


def should_skip_dir(rel: Path) -> bool:
    return any(part in SKIP_DIR_NAMES for part in rel.parts)


def is_test_path(rel: str) -> bool:
    return (
        rel.startswith("tests/")
        or "/test/" in rel
        or "/tests/" in rel
        or rel.endswith("_test.cpp")
        or rel.endswith(".test.cpp")
    )


def iter_cmakelists(root: Path):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [
            d for d in dirnames if d not in SKIP_DIR_NAMES and not d.startswith("build")
        ]
        if "CMakeLists.txt" in filenames:
            yield Path(dirpath) / "CMakeLists.txt"


def cmake_is_glob(text: str) -> bool:
    return bool(
        "GLOB_RECURSE SOURCES" in text
        or "src/*.cpp" in text
        or GLOB_FULL.search(text)
        or ("file(GLOB" in text and "*.cpp" in text)
    )


def collect_cmake_maps(root: Path) -> tuple[set[Path], set[Path]]:
    """Return (explicit_sources, glob_sources)."""
    explicit: set[Path] = set()
    globbed: set[Path] = set()

    for cmake in iter_cmakelists(root):
        try:
            text = cmake.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        base = cmake.parent
        try:
            base.relative_to(root)
        except ValueError:
            continue

        if cmake_is_glob(text):
            for cpp in base.rglob("*.cpp"):
                if should_skip_dir(cpp.relative_to(root)):
                    continue
                globbed.add(cpp.resolve())
            continue

        for match in CPP_REF.finditer(text):
            rel = match.group(1) or match.group(2)
            if not rel or "$" in rel or rel.startswith("/") or "*" in rel:
                continue
            if rel.startswith("http"):
                continue
            candidate = (base / rel).resolve()
            try:
                candidate.relative_to(root)
            except ValueError:
                continue
            if candidate.is_file() and candidate.suffix == ".cpp":
                explicit.add(candidate)
    return explicit, globbed


def collect_tree_cpp(root: Path, rel_roots: list[str]) -> list[Path]:
    out: list[Path] = []
    for rel in rel_roots:
        base = root / rel
        if not base.is_dir():
            continue
        for cpp in base.rglob("*.cpp"):
            if should_skip_dir(cpp.relative_to(root)):
                continue
            out.append(cpp.resolve())
    return out


def rel_of(root: Path, path: Path) -> str | None:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return None


def write_list(path: Path, rows: list[str]) -> None:
    path.write_text("\n".join(rows) + ("\n" if rows else ""), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--out-dir", type=Path, default=Path("build_results"))
    args = parser.parse_args()

    root = args.root.resolve()
    out_dir = args.out_dir if args.out_dir.is_absolute() else (root / args.out_dir)
    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    explicit, globbed = collect_cmake_maps(root)
    tree_cpp = collect_tree_cpp(
        root, ["packages", "external", "generated", "village", "tests"]
    )

    gate: list[str] = []
    glob_list: list[str] = []
    generated: list[str] = []
    tests_list: list[str] = []
    orphan: list[str] = []

    explicit_rel = {rel_of(root, p) for p in explicit}
    explicit_rel.discard(None)
    glob_rel = {rel_of(root, p) for p in globbed}
    glob_rel.discard(None)

    seen = set()
    for cpp in sorted(tree_cpp, key=lambda p: p.as_posix()):
        rel = rel_of(root, cpp)
        if not rel or rel in seen:
            continue
        seen.add(rel)

        if rel.startswith("generated/"):
            generated.append(rel)
            continue
        if is_test_path(rel):
            tests_list.append(rel)
            continue
        if rel in explicit_rel:
            gate.append(rel)
            continue
        if rel in glob_rel:
            glob_list.append(rel)
            continue
        orphan.append(rel)

    # Explicit cmake sources outside scanned trees (e.g. top-level demos)
    for rel in sorted(explicit_rel):
        if rel in seen:
            continue
        if is_test_path(rel):
            tests_list.append(rel)
        else:
            gate.append(rel)

    write_list(out_dir / "cmake_sources.txt", gate)
    write_list(out_dir / "glob_sources.txt", glob_list)
    write_list(out_dir / "generated_sources.txt", generated)
    write_list(out_dir / "test_sources.txt", sorted(set(tests_list)))
    write_list(out_dir / "orphan_sources.txt", orphan)

    summary = {
        "canonical_count": len(gate),
        "glob_count": len(glob_list),
        "generated_count": len(generated),
        "test_count": len(set(tests_list)),
        "orphan_count": len(orphan),
        "cmake_explicit_total": len(explicit),
        "cmake_glob_total": len(globbed),
        "tree_cpp_total": len(tree_cpp),
    }
    (out_dir / "inventory_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )

    print("=== C++ source inventory ===")
    for k, v in summary.items():
        print(f"  {k}: {v}")
    print(f"Wrote lists under {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
