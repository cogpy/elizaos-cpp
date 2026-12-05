#!/usr/bin/env python3
"""Quarantine orphan transpile residue next to CMake stub sources.

Default policy is **archive for mining**, not permanent deletion:

  * Unlisted .cpp/.hpp/.h under packages/ and external/ are moved to
    archive/orphans/<original-rel-path> so they can be promoted later.
  * Known junk (*_COMPLETE.cpp, *_mock_backup.cpp) may be deleted with
    --delete-junk.
  * CMake-listed sources and matching sidecar headers are never touched.
  * generated/ is never touched (optional via ELIZAOS_BUILD_GENERATED).

Integration path (preferred over quarantine):
  python3 scripts/ci/promote_orphan_source.py --help

Usage:
  python3 scripts/ci/quarantine_orphan_sources.py --dry-run
  python3 scripts/ci/quarantine_orphan_sources.py --apply
  python3 scripts/ci/quarantine_orphan_sources.py --apply --delete-junk
  python3 scripts/ci/quarantine_orphan_sources.py --apply --hard-delete   # legacy
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

SKIP_DIR_NAMES = {".git", "build", "build2", "node_modules", "_deps", "archive"}

CPP_REF = re.compile(
    r"""(?:["']([^"']+\.cpp)["']|(?<![\w.])((?:\./)?(?:[\w./-]+/)?[\w.-]+\.cpp)(?![\w.]))"""
)
GLOB_FULL = re.compile(
    r"file\s*\(\s*GLOB(?:_RECURSE)?\s+\w+\s+[\"'][^\"']*\.cpp", re.I
)
JUNK_NAME_RES = [
    re.compile(r".*_COMPLETE\.cpp$"),
    re.compile(r".*_mock_backup\.cpp$"),
]


def collect_cmake_listed(root: Path) -> set[Path]:
    listed: set[Path] = set()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_NAMES]
        if "CMakeLists.txt" not in filenames:
            continue
        cmake = Path(dirpath) / "CMakeLists.txt"
        text = cmake.read_text(encoding="utf-8", errors="replace")
        base = cmake.parent
        try:
            base.relative_to(root)
        except ValueError:
            continue

        if (
            "GLOB_RECURSE SOURCES" in text
            or "src/*.cpp" in text
            or GLOB_FULL.search(text)
            or ("file(GLOB" in text and "*.cpp" in text)
        ):
            for cpp in base.rglob("*.cpp"):
                listed.add(cpp.resolve())
            for hpp in base.rglob("*.hpp"):
                listed.add(hpp.resolve())
            continue

        for match in CPP_REF.finditer(text):
            rel = match.group(1) or match.group(2)
            if not rel or "$" in rel or rel.startswith("/") or "*" in rel:
                continue
            cand = (base / rel).resolve()
            if cand.is_file() and cand.suffix == ".cpp":
                listed.add(cand)
                for ext in (".hpp", ".h"):
                    h = cand.with_suffix(ext)
                    if h.is_file():
                        listed.add(h.resolve())
    return listed


def is_junk(path: Path) -> bool:
    return any(r.match(path.name) for r in JUNK_NAME_RES)


def classify_candidate(rel_s: str, path: Path) -> bool:
    """Return True if this unlisted file is a quarantine candidate."""
    junk = is_junk(path)
    nested_pkg = "/packages/" in ("/" + rel_s)
    in_src = "/src/" in rel_s
    hotspot = any(
        rel_s.startswith(h)
        for h in (
            "external/classified/packages/",
            "external/spartan/",
            "external/discrub_ext/",
            "external/elizaos_github_io/",
            "external/trust_scoreboard/",
            "external/elizas_list/",
            "external/the_org/",
            "external/elizas_world/",
            "packages/integration/otaku/",
            "packages/integration/otc_agent/",
            "packages/integration/autonomous_starter/",
            "packages/integration/SWEagent/",
            "packages/integration/mcp_gateway/",
            "packages/starters/eliza_nextjs_starter/",
            "packages/starters/eliza_3d_hyperfy_starter/",
            "packages/plugins/eliza_plugin_starter/",
            "packages/plugins/plugin_specification/",
        )
    )
    core_infra = rel_s.startswith(("packages/core/", "packages/infrastructure/"))

    if junk or nested_pkg or hotspot or (core_infra and in_src):
        return True
    if in_src:
        return True
    return False


def git_tracked_set(root: Path) -> set[str]:
    try:
        out = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return set()
    return set(out.decode().split("\0"))


def archive_one(root: Path, path: Path, tracked: set[str]) -> str:
    """Move path into archive/orphans/<rel>. Returns action label."""
    rel = path.relative_to(root)
    dest = root / "archive" / "orphans" / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        if dest.stat().st_size == path.stat().st_size:
            path.unlink()
        else:
            stem, suffix = dest.stem, dest.suffix
            n = 1
            while True:
                alt = dest.with_name(f"{stem}.v{n}{suffix}")
                if not alt.exists():
                    dest = alt
                    break
                n += 1
            shutil.move(str(path), str(dest))
    else:
        shutil.move(str(path), str(dest))

    rel_s = rel.as_posix()
    if rel_s in tracked:
        subprocess.call(
            ["git", "rm", "-f", "--cached", "--ignore-unmatch", "--", rel_s],
            cwd=root,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    return f"archived:{rel_s}"


def delete_one(root: Path, path: Path, tracked: set[str]) -> str:
    rel_s = path.relative_to(root).as_posix()
    if rel_s in tracked:
        subprocess.check_call(
            ["git", "rm", "-f", "--ignore-unmatch", "--", rel_s],
            cwd=root,
            stdout=subprocess.DEVNULL,
        )
    else:
        try:
            path.unlink()
        except OSError as e:
            print(f"warn: could not unlink {path}: {e}", file=sys.stderr)
            return f"failed:{rel_s}"
    return f"deleted:{rel_s}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument("--apply", action="store_true", help="Apply changes (default dry-run)")
    ap.add_argument("--dry-run", action="store_true", help="Report only (default)")
    ap.add_argument(
        "--hard-delete",
        action="store_true",
        help="Legacy: permanently delete candidates instead of archiving",
    )
    ap.add_argument(
        "--delete-junk",
        action="store_true",
        help="Permanently delete junk-named files; others still archived",
    )
    ap.add_argument(
        "--junk-only",
        action="store_true",
        help="Only consider junk-named files as candidates",
    )
    args = ap.parse_args()
    if not args.apply:
        args.dry_run = True

    root = args.root.resolve()
    listed = collect_cmake_listed(root)
    print(f"CMake-listed sources+sidecars: {len(listed)}")
    print(
        "Policy: "
        + (
            "HARD DELETE"
            if args.hard_delete
            else "ARCHIVE to archive/orphans/ (junk may delete)"
        )
    )

    scan_prefixes = (
        "packages/core",
        "packages/infrastructure",
        "packages/integration",
        "packages/plugins",
        "packages/starters",
        "packages/applications",
        "external",
    )

    to_remove: list[Path] = []
    for prefix in scan_prefixes:
        base = root / prefix
        if not base.is_dir():
            continue
        for path in base.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix not in {".cpp", ".hpp", ".h"}:
                continue
            rel = path.relative_to(root)
            if any(p in SKIP_DIR_NAMES for p in rel.parts):
                continue
            if "include/elizaos" in rel.as_posix():
                continue
            if path.resolve() in listed:
                continue

            rel_s = rel.as_posix()
            if args.junk_only and not is_junk(path):
                continue
            if classify_candidate(rel_s, path):
                to_remove.append(path)

    uniq = sorted({p.resolve() for p in to_remove}, key=lambda p: str(p))
    print(f"Orphan quarantine candidates: {len(uniq)}")
    for p in uniq[:30]:
        tag = "junk" if is_junk(p) else "mine"
        print(f"  [{tag}] {p.relative_to(root)}")
    if len(uniq) > 30:
        print(f"  ... and {len(uniq) - 30} more")

    leaked = [p for p in uniq if p in listed]
    if leaked:
        print("ERROR: would remove cmake-listed files:", file=sys.stderr)
        for p in leaked[:20]:
            print("  ", p.relative_to(root), file=sys.stderr)
        return 2

    if args.dry_run:
        print("Dry-run only. Re-run with --apply to archive (or --hard-delete).")
        print("Prefer promotion: python3 scripts/ci/promote_orphan_source.py --help")
        return 0

    tracked = git_tracked_set(root)
    archived = deleted = failed = 0
    for p in uniq:
        if not p.exists():
            continue
        try:
            if args.hard_delete or (args.delete_junk and is_junk(p)):
                label = delete_one(root, p, tracked)
            else:
                label = archive_one(root, p, tracked)
        except OSError as e:
            print(f"warn: {p}: {e}", file=sys.stderr)
            failed += 1
            continue
        if label.startswith("archived:"):
            archived += 1
        elif label.startswith("deleted:"):
            deleted += 1
        else:
            failed += 1

    print(
        f"Done: archived={archived} deleted={deleted} failed={failed} "
        f"(of {len(uniq)} candidates)"
    )
    print(
        "Mine archives via archive/orphans/ then promote with "
        "scripts/ci/promote_orphan_source.py"
    )
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
