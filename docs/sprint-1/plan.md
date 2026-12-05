# Sprint 1 — Build Validation & CI Hardening

> Sprint Goal: Verify cross-platform builds compile cleanly, fix test hangs, and ensure CI pipeline is green.
> Branch: feature/sprint-1
> Estimated effort: 2-3 days

## Prioritized Task List

| # | Task | Owner | Est | Description |
|---|------|-------|-----|-------------|
| 1 | Windows MSVC build verification | Sage | 2h | Run full CMake build on Windows with MSVC, fix any compiler errors/warnings |
| 2 | Test suite hang diagnosis | Sage | 3h | Identify tests that hang, add timeouts, fix threading issues |
| 3 | the_org_demo linker fix | Nova | 2h | Resolve undefined reference errors in the_org_demo target |
| 4 | CI workflow validation | Milo | 2h | Verify cpp-build.yml runs end-to-end, fix any failures |
| 5 | Generated module cleanup | Nova | 2h | Scan generated/ for TypeScript syntax leakage, fix invalid C++ |
| 6 | Test coverage report | Ivy | 1h | Run full test suite, document pass/fail rates per module |

## Work Schedule

### Phase 1: Build Verification (tasks 1-2)
- Verify CMake configuration on Windows MSVC and Linux GCC
- Identify and fix any platform-specific compilation failures
- Diagnose test hangs by running suites individually
- Checkpoint commit after phase

### Phase 2: Fix & Harden (tasks 3-5)
- Fix the_org_demo linker errors
- Validate CI workflows run green
- Clean up any invalid C++ in generated modules
- Checkpoint commit after phase

### Phase 3: QA & Documentation (task 6)
- Run complete test suite with --verbose
- Document test results
- Update progress tracker
- Final commit

## Success Criteria

- [ ] CMake configure + build succeeds on Windows MSVC (or CI equivalent)
- [ ] CMake configure + build succeeds on Linux GCC
- [ ] Full test suite runs to completion without hangs (with timeouts)
- [ ] the_org_demo target links successfully
- [ ] cpp-build.yml CI workflow passes
- [ ] No TypeScript syntax remains in generated/ module source files
- [ ] Test coverage report written with pass rates

## What's NOT in This Sprint

| Feature | Reason |
|---------|--------|
| Performance benchmarks | Deferred to Sprint 3 — need stable build first |
| New module development | Build stability takes priority over features |
| Packaging (Chocolatey/APT) | Blocked on green CI — Sprint 3 |
| Documentation rewrite | Polish after build stability is confirmed |

## Agent Prompt

> Read PROJECT_BRIEF.md, then read docs/sprint-1/plan.md. Execute Sprint 1.
>
> First: git pull origin main && git checkout -b feature/sprint-1
>
> Close GitHub Issues in commits: "fix: description (Fixes #NN)"
> Update docs/sprint-1/progress.md after each phase.
> When done, push and create PR: git push origin feature/sprint-1
> Follow Sections 12-14 of PROJECT_BRIEF.md.
