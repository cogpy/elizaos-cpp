# Archive

This directory contains deprecated, superseded, or experimental content that has been retired from the active codebase.

## Contents

| Directory / File | Reason Archived |
|---|---|
| `binaries/` | Compiled test/demo executables (should not be committed) |
| `logs/` | Build and runtime log files |
| `REMAINING_IMPLEMENTATIONS.cpp` | Placeholder stub file — superseded |
| `INTEGRATION_*.cpp` | Loose integration snippets incorporated into packages |
| `.gitignore.backup` | Backup of root `.gitignore` |

## Large Deprecated Directories (gitignore-excluded)

The following large auto-generated/obsolete directories remain in the working tree but are
excluded from version control via the root `.gitignore`. They can be safely deleted:

| Directory | Reason Deprecated |
|---|---|
| `excpp_old/` | Superseded transpiler output — replaced by `excpp/` |
| `excpp_old_backup/` | Backup of superseded transpiler output |
| `excpp1/` | First-generation transpiler output — superseded |
| `cpp_generated/` | Intermediate generated code — superseded by `cpp/` packages |
| `cpp_hybrid/` | Experimental hybrid transpiler output |
| `cpp_merge/` | Experimental merge of transpiler outputs |
| `output_multi_full/` | Multi-transpiler full output — superseded |

To clean them up locally:
```bash
rm -rf excpp_old excpp_old_backup excpp1 cpp_generated cpp_hybrid cpp_merge output_multi_full
```

All contents of this `archive/` directory itself are excluded from version control
via the `.gitignore` in this directory, except for this `README.md`.

To restore archived content, check git history before the archival commit.

## Transpile residue quarantine (2026-08)

Large approximate TypeScript→C++ transpile dumps that previously sat beside
hand-written CMake stub sources under `packages/` and `external/` were removed
from the active tree (commit `eaf4edff`). Canonical product sources are the
files listed in each module `CMakeLists.txt`.

### Mining (preferred over bulk restore)

- Path index of deleted orphans: `scripts/ci/data/quarantined_eaf4edff.txt`
- Recover a single file: `git show eaf4edff^:<path> > /tmp/orphan-mine/...`
- Local archive drops (gitignored): `archive/orphans/<original-rel-path>`

### Integrate by promotion, not undelete

See **`docs/ORPHAN_INTEGRATION.md`**.

```bash
# Audit buckets
python3 scripts/ci/inventory_cpp_sources.py --out-dir build_results

# Quarantine defaults to ARCHIVE (not delete)
python3 scripts/ci/quarantine_orphan_sources.py --dry-run
python3 scripts/ci/quarantine_orphan_sources.py --apply

# Promote a rewritten TU into CMake-listed canonical sources
python3 scripts/ci/promote_orphan_source.py \
  --source /tmp/orphan-mine/rewritten.cpp \
  --dest packages/core/core/src/actions.cpp \
  --cmake packages/core/core/CMakeLists.txt \
  --apply
```

Junk-only permanent delete remains available via `--delete-junk` / `--hard-delete`.

