# PROJECT_BRIEF.md — ElizaOS C++

> Last updated: 2026-06-29 | Sprint 1 | Status: In Progress

## 1. Project Overview

ElizaOS C++ is a high-performance C++17 implementation of the ElizaOS agent framework for building autonomous agents with advanced cognitive capabilities, distributed cognition, and adaptive attention allocation. The project serves researchers and developers building AGI-adjacent cognitive systems that require native performance, RAII memory safety, and multi-threaded execution.

## 2. Concept / Product Description

A layered cognitive architecture implementing:
- **Agent Loop** — Event-driven execution with pause/resume/step, thread synchronization, lifecycle management
- **Memory System** — Persistent storage, embedding-based retrieval, hypergraph knowledge representation, ECAN attention
- **Task Orchestration** — Workflow sequencing with dependency resolution, distributed coordination, adaptive scheduling
- **AI Core** — Decision-making, pattern recognition, reasoning, symbolic-neural integration
- **Communication** — Inter-agent messaging, external interfaces, multi-protocol support
- **Meta-Cognition** — Self-modification, introspection, emergent behavior support

Users define agent characters (personality, emotional model, knowledge base) and deploy them as autonomous actors with full cognitive processing pipelines.

## 3. Tech Stack

- **Language:** C++17 (MSVC on Windows, GCC/Clang on Linux/macOS)
- **Build System:** CMake 3.20+
- **Dependencies:** GoogleTest 1.12.1, nlohmann/json 3.11.3, libcurl, pthreads
- **Testing:** GoogleTest (863 tests, 72 suites)
- **CI/CD:** GitHub Actions (cpp-build, e2e-test-suite, codeql, code-coverage, transpiler)
- **Packaging:** Chocolatey (Windows), APT repository (Debian/Ubuntu)

## 4. Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Application Layer                             │
│  Autonomous Agents │ Multi-Agent Swarms │ Cognitive Applications │
└─────────────────────────────┬───────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                    Cognitive Layer                               │
│  Meta-Cognition │ Self-Modification │ Attention │ Pattern Recog. │
└─────────────────────────────┬───────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                    Processing Layer                              │
│  Agent Loop │ Task Orchestration │ Decision Engine │ Validation  │
└─────────────────────────────┬───────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                    Infrastructure Layer                          │
│  Memory Mgmt │ Communication Hub │ Browser Automation │ Logging  │
└─────────────────────────────┬───────────────────────────────────┘
                              │
┌─────────────────────────────▼───────────────────────────────────┐
│                    Foundation Layer                              │
│  Core Data Structures │ State Mgmt │ Event System │ Threading   │
└─────────────────────────────────────────────────────────────────┘
```

## 5. Key Files Map

| Area | Path | Contents |
|------|------|----------|
| Entry headers | `include/elizaos/` | All 58 public headers |
| Core logic | `packages/core/` | core, agentloop, agentmemory, agentaction, agentagenda, persistence |
| Infrastructure | `packages/infrastructure/` | agentcomms, agentlogger, agentshell, agentbrowser |
| Applications | `packages/applications/` | eliza, characters, knowledge, goal_manager |
| Integration | `packages/integration/` | auto_fun, cognitive_bridge, mcp_gateway, sweagent, otaku |
| Plugins | `packages/plugins/` | eliza_plugin_starter, plugin_specification, plugins_automation |
| External | `external/` | evolutionary, embodiment, multimedia, tools |
| Generated | `generated/` | Transpiler output modules (api, auth, cli, database, etc.) |
| Tests | `tests/` | Unit and integration tests |
| CI/CD | `.github/workflows/` | 16 GitHub Actions workflows |
| Build | `CMakeLists.txt` | Root CMake build configuration |
| Sprint docs | `docs/sprint-N/` | Plans, progress, done files |
| Architecture | `docs/architecture/` | Design documents and diagrams |
| Reports | `docs/reports/` | Status reports and analysis |

## 6. Team Roles

| Agent | Name | Role |
|-------|------|------|
| Producer | Remy | Sprint plans, coordination, merging, issue triage |
| Systems Engineer | Sage | Core C++ architecture, memory systems, threading |
| Cognitive Engineer | Nova | AI core, attention allocation, pattern recognition |
| Integration Engineer | Milo | Plugins, communication, external interfaces |
| QA Engineer | Ivy | Testing, benchmarks, bug filing, sign-off |

## 7. Sprint Status

| Sprint | Name | Status | Scope |
|--------|------|--------|-------|
| 0 | Architecture & 100% Coverage | ✅ Done | All 47 modules at 100% function coverage, 863 tests |
| 1 | Build Validation & CI Hardening | 🔨 In Progress | Cross-platform build verification, test stability, CI fixes |

## 8. Current State (rewrite every sprint)

**What works:**
- All 47 C++ modules implemented (1,466 functions, 31,861 lines)
- 863 unit tests across 72 test suites
- CMake configuration passes on Linux
- GitHub Actions: transpiler, implementation-tracker running
- TypeScript-to-C++ transpiler v3.0 functional

**What doesn't work yet:**
- Full test suite may hang on some platforms (timing/threading issues)
- `the_org_demo` has linker errors (undefined references)
- Windows MSVC build needs verification
- Some generated modules may have residual TypeScript patterns

**What's next:**
- Sprint 1: Verify cross-platform builds, fix test hangs, harden CI pipeline
- Sprint 2: Demo applications, integration testing, documentation polish
- Sprint 3: Performance benchmarks, packaging, release preparation

## 9. Security Rules

1. Secrets live in environment variables only — never in code or git.
2. No API keys, tokens, or credentials in source files.
3. External network calls use libcurl with proper TLS verification.
4. Thread safety enforced via RAII locks — no raw mutex manipulation.
5. Input validation on all inter-agent messages.

## 10. How to Run Locally

```bash
# Clone and build
git clone https://github.com/hurdcog/elizaos.cpp.git
cd elizaos.cpp
mkdir build && cd build
cmake .. -DCMAKE_BUILD_TYPE=Debug
cmake --build . -j$(nproc)    # Linux/macOS
cmake --build . -- /maxcpucount  # Windows MSVC

# Run tests
ctest --verbose
# Or run specific test suite:
./tests/elizaos_tests --gtest_filter="AgentMemoryTest.*"
```

**Prerequisites:** CMake 3.20+, C++17 compiler, libcurl-dev, git

## 11. How to Deploy

**CI/CD Pipeline:**
- Push to `main` triggers `cpp-build.yml` → build + test
- Push to `main`/`develop` triggers `transpiler.yml` → transpile TS → commit generated files
- Tags trigger `release.yml` → build artifacts + GitHub Release
- `chocolatey-package.yml` and `apt-repository.yml` for packaging

**Manual release:**
```bash
git tag v1.x.x
git push origin v1.x.x
```

## 12. Cross-Chat Handoff Protocol

Every sprint chat must do these before finishing:

1. Write `docs/sprint-N/done.md` — what was built, what's not done, what needs manual setup, files changed/created
2. Update PROJECT_BRIEF.md: Section 7 (mark sprint done) + Section 8 (rewrite current state)
3. Commit all changes with descriptive message: `sprint-N: <summary>`

This is how context survives across chats. If skipped, the next chat starts blind and may overwrite or duplicate work. The repo is the shared memory — keep it accurate.

## 13. Bug & Fix Tracking

Bugs are tracked as GitHub Issues on the repo. Single source of truth for all teams.

**For QA (Ivy):** File bugs as GitHub Issues with labels (`bug`, `severity:blocker/major/minor`). Include: component, steps to reproduce, expected vs actual. When no blockers found: write `docs/qa/sprint-N-signoff.md` with test count, pass rate, explicit "no blockers" statement.

**For Dev Team (Sage/Nova/Milo):** Check GitHub Issues before starting work. Fix blockers and majors before polish. Use GitHub closing keywords in commits: `fix: description (Fixes #42)`. For reference-only, use `Refs #42`.

**For feature ideas:** add to `docs/ideas-backlog.md`.

## 14. Multi-Repo Setup

Each team works in their own separate clone of the repo. No worktrees shared between agents.

**Teams:**
- Producer (Remy) on `main` (coordination hub)
- Dev Team (Sage/Nova/Milo) on `feature/sprint-N`
- QA (Ivy) on `feature/qa-N`

**Branch strategy:** Feature branches → PR → regular merge to main. Never push directly to main. Never squash. Never rebase feature branches (causes commit loss).

```bash
git clone https://github.com/hurdcog/elizaos.cpp.git elizaos-dev
cd elizaos-dev
git checkout -b feature/sprint-1
```
