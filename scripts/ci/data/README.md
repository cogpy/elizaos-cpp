# CI data

## `quarantined_eaf4edff.txt`

Complete list of `.cpp`/`.hpp`/`.h` paths removed by quarantine commit
`eaf4edff` (Repair cpp-build-all: truthful buckets, quarantine orphans).

Use this as a **mine index**, not a restore list:

```bash
grep '^packages/core/' scripts/ci/data/quarantined_eaf4edff.txt
git show eaf4edff^:packages/core/core/src/actions.cpp | less
```

Promote rewritten sources with `scripts/ci/promote_orphan_source.py`.
See `docs/ORPHAN_INTEGRATION.md`.
