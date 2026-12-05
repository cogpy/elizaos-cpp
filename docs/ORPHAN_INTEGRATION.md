# Orphan Integration (Promote, Don't Quarantine-Delete)

## Buckets

| Bucket | Meaning | CI role |
|---|---|---|
| **canonical** | Explicitly listed in module `CMakeLists.txt` | **Gate** — must be 100% syntax-clean |
| **glob** | Covered only by `file(GLOB…)` modules | Report-only |
| **generated/** | Separate tree (`ELIZAOS_BUILD_GENERATED`) | Report-only |
| **orphan** | On disk under `packages/`/`external/` but **not** CMake-covered | Informational; growth warns |

Tools:

```bash
python3 scripts/ci/inventory_cpp_sources.py --out-dir build_results
python3 scripts/ci/quarantine_orphan_sources.py --dry-run
python3 scripts/ci/promote_orphan_source.py --help
scripts/ci/fail_never_syntax_check.sh
```

## Principle

Treat each orphan as a **candidate source of intent**. Integration means:

1. Match (or deliberately grow) the public header under `include/*.hpp`
2. **Explicitly list** the `.cpp` in the module `CMakeLists.txt`
3. Compile in the **canonical** bucket and link real deps
4. Add focused tests under `tests/`

Anything that cannot meet that bar stays in git history or `archive/orphans/` — never as an unlisted companion beside a stub.

## Mining

Quarantine commit `eaf4edff` removed ~4934 transpile-residue files. Paths are listed in:

- `scripts/ci/data/quarantined_eaf4edff.txt`

```bash
# Extract one file for reading (do not bulk checkout into the live tree)
mkdir -p /tmp/orphan-mine
git show eaf4edff^:packages/core/core/src/actions.cpp > /tmp/orphan-mine/actions.cpp

# Or, if quarantine --apply archived newer residue:
ls archive/orphans/
```

Triage fates: **Discard** / **Intent-only** (rewrite) / **Salvage** (fix + list) / **Relocate** (optional target).

## Promote path (default)

```bash
# After rewriting to production C++17 against include/*.hpp:
python3 scripts/ci/promote_orphan_source.py \
  --source /tmp/orphan-mine/actions_rewritten.cpp \
  --dest packages/core/core/src/actions.cpp \
  --cmake packages/core/core/CMakeLists.txt \
  --apply

# Inventory must show the file in cmake_sources.txt, not orphan_sources.txt
python3 scripts/ci/inventory_cpp_sources.py --out-dir build_results
grep actions.cpp build_results/cmake_sources.txt
```

The promoter refuses obvious TypeScript leakage (`=>`, `await`, `===`, `express.`, empty transpile shells) unless `--allow-ts-leakage` is forced.

## Quarantine path (when dumps reappear)

Default is **archive**, not delete:

```bash
python3 scripts/ci/quarantine_orphan_sources.py --dry-run
python3 scripts/ci/quarantine_orphan_sources.py --apply              # → archive/orphans/
python3 scripts/ci/quarantine_orphan_sources.py --apply --delete-junk
python3 scripts/ci/quarantine_orphan_sources.py --apply --hard-delete # legacy wipe
```

## Example promotion (core Action/Provider registry)

Orphan `packages/core/core/src/action(s).cpp` were TS residue. They were **not** restored raw.

Instead, `include/core.hpp` gained `FunctionAction`, `ActionRegistry`, `FunctionProvider`, and `ProviderRegistry`, implemented in canonical:

- `packages/core/core/src/actions.cpp` (listed in `packages/core/core/CMakeLists.txt`)
- Covered by `tests/core_test.cpp` (`CoreActionRegistry`, `CoreProviderRegistry`)

## Validation envelope

After each promotion batch:

1. `inventory_cpp_sources.py` — orphan count near 0; canonical rises only for intentional files
2. `fail_never_syntax_check.sh` — canonical 100%; orphan growth warns
3. Module build + focused `ctest -R core_test`
4. No TS leakage tokens in gate sources

## Anti-patterns

- Bulk `git checkout eaf4edff^ -- packages external`
- Switching gate modules to `file(GLOB_RECURSE)` to “cover” orphans
- Leaving unlisted files on disk “for later”
- Counting transpile line volume as completion
