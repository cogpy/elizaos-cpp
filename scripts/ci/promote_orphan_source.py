#!/usr/bin/env python3
"""Promote a mined orphan into a CMake-listed canonical source.

Integration path (preferred over quarantine):

  1. Mine intent from git history or archive/orphans/
  2. Rewrite as production C++17 against include/*.hpp
  3. Place under the module src/ tree
  4. List explicitly in that module's CMakeLists.txt
  5. Prove with inventory (canonical, not orphan) + syntax/tests

This helper automates steps 3–5 for a single translation unit.

Usage:
  # Dry-run: show what would happen
  python3 scripts/ci/promote_orphan_source.py \\
      --source /tmp/orphan-mine/actions.cpp \\
      --dest packages/core/core/src/actions.cpp \\
      --cmake packages/core/core/CMakeLists.txt

  # Apply copy + CMake edit + inventory check
  python3 scripts/ci/promote_orphan_source.py \\
      --source ./path/to/rewritten.cpp \\
      --dest packages/core/core/src/actions.cpp \\
      --cmake packages/core/core/CMakeLists.txt \\
      --apply

  # Only ensure CMake lists an already-present file
  python3 scripts/ci/promote_orphan_source.py \\
      --dest packages/core/core/src/actions.cpp \\
      --cmake packages/core/core/CMakeLists.txt \\
      --cmake-only --apply

Anti-patterns this refuses:
  - Promoting into generated/
  - Leaving the file unlisted (orphan)
  - Obvious TypeScript leakage tokens in the promoted body
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TS_LEAK_PATTERNS = [
    (re.compile(r"=>"), "arrow function '=>'"),
    (re.compile(r"\bawait\b"), "await"),
    (re.compile(r"==="), "===",),
    (re.compile(r"\bexpress\s*\."), "express."),
    (re.compile(r"object\s*::\s*pair"), "object::pair TS residue"),
    (re.compile(r"\bPromise\s*<"), "Promise<"),
    (re.compile(r"No std::function implementations found"), "empty transpile shell"),
]

# Match add_library(<name> <TYPE>? <sources...>)
ADD_LIBRARY_RE = re.compile(
    r"(add_library\s*\(\s*([^\s)]+)\s+(?:STATIC|SHARED|MODULE|OBJECT|INTERFACE)?\s*)"
    r"([^)]*)\)",
    re.I | re.S,
)


def detect_ts_leakage(text: str) -> list[str]:
    hits: list[str] = []
    for pat, label in TS_LEAK_PATTERNS:
        if pat.search(text):
            hits.append(label)
    return hits


def ensure_cmake_lists(cmake_path: Path, rel_from_cmake: str) -> bool:
    """Insert rel_from_cmake into the first add_library sources if missing.

    Returns True if the file was modified.
    """
    text = cmake_path.read_text(encoding="utf-8")
    # Already present as a token?
    if re.search(rf"(?m)^\s*{re.escape(rel_from_cmake)}\s*$", text) or re.search(
        rf"\b{re.escape(rel_from_cmake)}\b", text
    ):
        return False

    match = ADD_LIBRARY_RE.search(text)
    if not match:
        raise SystemExit(
            f"ERROR: no add_library() found in {cmake_path}; list the source manually"
        )

    prefix, _name, sources = match.group(1), match.group(2), match.group(3)
    # Preserve indentation from existing sources
    indent = "    "
    for line in sources.splitlines():
        if line.strip():
            leading = len(line) - len(line.lstrip(" "))
            if leading > 0:
                indent = " " * leading
            break

    sources_stripped = sources.rstrip()
    if sources_stripped and not sources_stripped.endswith("\n"):
        insertion = f"\n{indent}{rel_from_cmake}\n"
    else:
        insertion = f"{indent}{rel_from_cmake}\n"

    new_sources = sources_stripped + insertion
    start, end = match.span()
    # Rebuild the matched add_library call
    # match.group(0) ends with ')'
    rebuilt = f"{prefix}{new_sources})"
    # If original had STATIC etc already in prefix, fine.
    new_text = text[:start] + rebuilt + text[end:]
    cmake_path.write_text(new_text, encoding="utf-8")
    return True


def run_inventory(root: Path) -> dict:
    out_dir = Path(tempfile.mkdtemp(prefix="elizaos-promote-"))
    script = root / "scripts" / "ci" / "inventory_cpp_sources.py"
    subprocess.check_call(
        [
            sys.executable,
            str(script),
            "--root",
            str(root),
            "--out-dir",
            str(out_dir),
        ],
        cwd=root,
    )
    summary = (out_dir / "inventory_summary.json").read_text(encoding="utf-8")
    cmake_list = (out_dir / "cmake_sources.txt").read_text(encoding="utf-8").splitlines()
    orphan_list = (out_dir / "orphan_sources.txt").read_text(encoding="utf-8").splitlines()
    return {
        "out_dir": out_dir,
        "summary_raw": summary,
        "cmake": set(cmake_list),
        "orphan": set(orphan_list),
    }


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument(
        "--source",
        type=Path,
        help="Rewritten source to copy from (optional with --cmake-only)",
    )
    ap.add_argument(
        "--dest",
        type=Path,
        required=True,
        help="Destination path relative to repo root or absolute",
    )
    ap.add_argument(
        "--cmake",
        type=Path,
        required=True,
        help="Module CMakeLists.txt that must list the destination",
    )
    ap.add_argument(
        "--apply",
        action="store_true",
        help="Write files (default is dry-run)",
    )
    ap.add_argument(
        "--cmake-only",
        action="store_true",
        help="Do not copy; only ensure CMake lists --dest",
    )
    ap.add_argument(
        "--allow-ts-leakage",
        action="store_true",
        help="Do not fail on TypeScript leakage tokens (not recommended)",
    )
    ap.add_argument(
        "--skip-inventory",
        action="store_true",
        help="Skip post-promote inventory verification",
    )
    args = ap.parse_args()

    root = args.root.resolve()
    dest = args.dest if args.dest.is_absolute() else (root / args.dest)
    dest = dest.resolve()
    cmake = args.cmake if args.cmake.is_absolute() else (root / args.cmake)
    cmake = cmake.resolve()

    try:
        dest.relative_to(root)
    except ValueError:
        print(f"ERROR: dest {dest} is outside repo root", file=sys.stderr)
        return 2

    rel_dest = dest.relative_to(root).as_posix()
    if rel_dest.startswith("generated/"):
        print(
            "ERROR: refusing to promote into generated/; use ELIZAOS_BUILD_GENERATED",
            file=sys.stderr,
        )
        return 2

    if not cmake.is_file():
        print(f"ERROR: CMakeLists not found: {cmake}", file=sys.stderr)
        return 2

    try:
        rel_from_cmake = dest.relative_to(cmake.parent).as_posix()
    except ValueError:
        print(
            f"ERROR: dest {dest} is not under CMake directory {cmake.parent}",
            file=sys.stderr,
        )
        return 2

    source_text = None
    if not args.cmake_only:
        if not args.source:
            print("ERROR: --source is required unless --cmake-only", file=sys.stderr)
            return 2
        source = args.source if args.source.is_absolute() else (root / args.source)
        if not source.is_file():
            print(f"ERROR: source not found: {source}", file=sys.stderr)
            return 2
        source_text = source.read_text(encoding="utf-8", errors="replace")
        leaks = detect_ts_leakage(source_text)
        if leaks and not args.allow_ts_leakage:
            print("ERROR: TypeScript leakage tokens in source:", file=sys.stderr)
            for L in leaks:
                print(f"  - {L}", file=sys.stderr)
            print(
                "Rewrite to C++17 against include/*.hpp, or pass --allow-ts-leakage",
                file=sys.stderr,
            )
            return 3
        if leaks:
            print("WARNING: TS leakage tokens present but allowed:", ", ".join(leaks))

    print("=== promote_orphan_source ===")
    print(f"  dest:   {rel_dest}")
    print(f"  cmake:  {cmake.relative_to(root).as_posix()}")
    print(f"  listed: {rel_from_cmake}")
    print(f"  mode:   {'APPLY' if args.apply else 'DRY-RUN'}")

    if not args.apply:
        print("Dry-run only. Re-run with --apply to write.")
        return 0

    if not args.cmake_only:
        assert source_text is not None
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(source_text, encoding="utf-8")
        print(f"  wrote {rel_dest} ({len(source_text)} bytes)")
    elif not dest.is_file():
        print(f"ERROR: --cmake-only but dest missing: {dest}", file=sys.stderr)
        return 2

    modified = ensure_cmake_lists(cmake, rel_from_cmake)
    if modified:
        print(f"  updated {cmake.relative_to(root).as_posix()} (+ {rel_from_cmake})")
    else:
        print(f"  cmake already lists {rel_from_cmake}")

    if args.skip_inventory:
        print("  inventory: skipped")
        return 0

    inv = run_inventory(root)
    in_cmake = rel_dest in inv["cmake"]
    in_orphan = rel_dest in inv["orphan"]
    print(f"  inventory out: {inv['out_dir']}")
    print(f"  in cmake_sources (canonical gate): {in_cmake}")
    print(f"  in orphan_sources: {in_orphan}")

    if in_orphan or not in_cmake:
        print(
            "ERROR: promotion did not land in canonical bucket. "
            "Check CMake path spelling and re-run inventory.",
            file=sys.stderr,
        )
        return 4

    print("OK: source is canonical (CMake-listed), not orphan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
