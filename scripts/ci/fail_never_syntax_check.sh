#!/usr/bin/env bash
# Bucketed per-file C++ syntax check for cpp-build-all.
# Buckets:
#   A. canonical — CMake-listed sources under packages/external (+ village etc.)
#   B. generated — generated/** sources
#   C. orphan    — remaining packages/external .cpp (informational)
#
# Exit codes:
#   0 — canonical bucket 100% (or empty) and policy thresholds met
#   1 — canonical failures or threshold breach
set -u
set +e

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$ROOT"

OUT_DIR="${OUT_DIR:-build_results}"
mkdir -p "$OUT_DIR"

python3 scripts/ci/inventory_cpp_sources.py --root "$ROOT" --out-dir "$OUT_DIR"

FLAGS=(-std=c++17 -fsyntax-only -w)
# System / project includes shared by all buckets
BASE_INCLUDES=(-I "$ROOT/include" -I /usr/include)
if pkg-config --exists gumbo 2>/dev/null; then
  # shellcheck disable=SC2207
  BASE_INCLUDES+=($(pkg-config --cflags gumbo))
fi
if pkg-config --exists libcurl 2>/dev/null; then
  # shellcheck disable=SC2207
  BASE_INCLUDES+=($(pkg-config --cflags libcurl))
fi

module_includes_for() {
  local file="$1"
  local rel="${file#"$ROOT"/}"
  local includes=()
  local dir
  dir="$(dirname "$rel")"
  includes+=(-I "$ROOT/$dir")

  local module=""
  case "$rel" in
    packages/*/*/*)
      module="$(echo "$rel" | cut -d/ -f1-3)"
      ;;
    packages/*/*)
      module="$(echo "$rel" | cut -d/ -f1-2)"
      ;;
    external/*/*|generated/*/*)
      module="$(echo "$rel" | cut -d/ -f1-2)"
      ;;
    village/*|tests/*)
      module="$(echo "$rel" | cut -d/ -f1)"
      ;;
  esac

  if [[ -n "$module" ]]; then
    [[ -d "$ROOT/$module/include" ]] && includes+=(-I "$ROOT/$module/include")
    [[ -d "$ROOT/$module/src" ]] && includes+=(-I "$ROOT/$module/src")
    includes+=(-I "$ROOT/$module")
    # Walk parents for nested package include dirs
    local p="$dir"
    while [[ "$p" != "." && "$p" != "/" ]]; do
      [[ -d "$ROOT/$p/include" ]] && includes+=(-I "$ROOT/$p/include")
      [[ -f "$ROOT/$p/CMakeLists.txt" ]] && includes+=(-I "$ROOT/$p")
      p="$(dirname "$p")"
    done
  fi

  # Always add common core src for hand-written headers living next to sources
  includes+=(-I "$ROOT/packages/core/core/src")
  printf '%s\n' "${includes[@]}"
}

check_list() {
  local bucket="$1"
  local list_file="$2"
  local success=0 failed=0 total=0
  local err_log="$OUT_DIR/errors_${bucket}.log"

  : >"$err_log"
  echo "=== Bucket: $bucket ==="

  if [[ ! -s "$list_file" ]]; then
    echo "  (no files)"
    echo "0 0 0"
    return 0
  fi

  while IFS= read -r rel || [[ -n "$rel" ]]; do
    [[ -z "$rel" ]] && continue
    local file="$ROOT/$rel"
    [[ -f "$file" ]] || continue
    total=$((total + 1))

    mapfile -t extra < <(module_includes_for "$file")
    local output
    output="$(g++ "${FLAGS[@]}" "${BASE_INCLUDES[@]}" "${extra[@]}" "$file" 2>&1)"
    local rc=$?
    if [[ $rc -eq 0 ]]; then
      success=$((success + 1))
    else
      failed=$((failed + 1))
      local first
      first="$(echo "$output" | head -1 | cut -c1-120)"
      echo "  FAIL: $rel"
      echo "        $first"
      {
        echo "=== $rel ==="
        echo "$output"
        echo ""
      } >>"$err_log"
    fi
  done <"$list_file"

  local pct=0
  if [[ $total -gt 0 ]]; then
    pct=$((success * 100 / total))
  fi
  echo "  Results: $success OK, $failed FAILED ($pct%)"
  echo "$success $failed $total"
}

# Merge error logs
: >"$OUT_DIR/errors.log"
echo "# Build Errors Log (bucketed)" >>"$OUT_DIR/errors.log"
echo "Generated: $(date -Iseconds)" >>"$OUT_DIR/errors.log"
echo "" >>"$OUT_DIR/errors.log"

read -r CAN_OK CAN_FAIL CAN_TOTAL < <(check_list canonical "$OUT_DIR/cmake_sources.txt" | tail -1)
if [[ -f "$OUT_DIR/errors_canonical.log" ]]; then
  cat "$OUT_DIR/errors_canonical.log" >>"$OUT_DIR/errors.log"
fi

read -r GEN_OK GEN_FAIL GEN_TOTAL < <(check_list generated "$OUT_DIR/generated_sources.txt" | tail -1)
if [[ -f "$OUT_DIR/errors_generated.log" ]]; then
  cat "$OUT_DIR/errors_generated.log" >>"$OUT_DIR/errors.log"
fi

GLOB_OK=0; GLOB_FAIL=0; GLOB_TOTAL=0
if [[ -s "$OUT_DIR/glob_sources.txt" ]]; then
  read -r GLOB_OK GLOB_FAIL GLOB_TOTAL < <(check_list glob "$OUT_DIR/glob_sources.txt" | tail -1)
  if [[ -f "$OUT_DIR/errors_glob.log" ]]; then
    echo "=== glob bucket: see errors_glob.log ($GLOB_FAIL failures) ===" >>"$OUT_DIR/errors.log"
  fi
fi

# Orphan scan is informational; still run for metrics
read -r ORP_OK ORP_FAIL ORP_TOTAL < <(check_list orphan "$OUT_DIR/orphan_sources.txt" | tail -1)
if [[ -f "$OUT_DIR/errors_orphan.log" ]]; then
  # Keep orphan errors in a separate full log to avoid huge primary log; summarize only
  echo "=== orphan bucket: see errors_orphan.log ($ORP_FAIL failures) ===" >>"$OUT_DIR/errors.log"
fi

orp_pct=0
if [[ $ORP_TOTAL -gt 0 ]]; then
  orp_pct=$((ORP_OK * 100 / ORP_TOTAL))
fi

can_pct=100
if [[ $CAN_TOTAL -gt 0 ]]; then
  can_pct=$((CAN_OK * 100 / CAN_TOTAL))
fi
gen_pct=100
if [[ $GEN_TOTAL -gt 0 ]]; then
  gen_pct=$((GEN_OK * 100 / GEN_TOTAL))
fi
glob_pct=100
if [[ $GLOB_TOTAL -gt 0 ]]; then
  glob_pct=$((GLOB_OK * 100 / GLOB_TOTAL))
fi

# Badge/gate uses canonical (must be 100%). Generated is scored separately
# until ELIZAOS_BUILD_GENERATED trees are cleaned to ≥80%.
gate_total=$CAN_TOTAL
gate_ok=$CAN_OK
gate_fail=$CAN_FAIL
gate_pct=$can_pct

cat >"$OUT_DIR/summary.json" <<EOF
{
  "timestamp": "$(date -Iseconds)",
  "buckets": {
    "canonical": {"total": $CAN_TOTAL, "success": $CAN_OK, "failed": $CAN_FAIL, "success_rate": "${can_pct}%"},
    "generated": {"total": $GEN_TOTAL, "success": $GEN_OK, "failed": $GEN_FAIL, "success_rate": "${gen_pct}%"},
    "glob": {"total": $GLOB_TOTAL, "success": $GLOB_OK, "failed": $GLOB_FAIL, "success_rate": "${glob_pct}%"},
    "orphan": {"total": $ORP_TOTAL, "success": $ORP_OK, "failed": $ORP_FAIL, "success_rate": "${orp_pct}%"}
  },
  "gate": {
    "name": "canonical",
    "total_files": $gate_total,
    "success": $gate_ok,
    "failed": $gate_fail,
    "success_rate": "${gate_pct}%"
  },
  "total_files": $gate_total,
  "success": $gate_ok,
  "failed": $gate_fail,
  "success_rate": "${gate_pct}%"
}
EOF

echo "========================================"
echo "=== BUCKETED BUILD SUMMARY ==="
echo "Canonical: $CAN_OK/$CAN_TOTAL (${can_pct}%)  <- GATE"
echo "Glob:      $GLOB_OK/$GLOB_TOTAL (${glob_pct}%)  [report]"
echo "Generated: $GEN_OK/$GEN_TOTAL (${gen_pct}%)  [report]"
echo "Orphan:    $ORP_OK/$ORP_TOTAL (${orp_pct}%)  [informational]"
echo "========================================"

# Policy gates
EXIT=0
if [[ $CAN_TOTAL -eq 0 ]]; then
  echo "::error::Canonical bucket is empty — inventory/CMake source discovery failed."
  EXIT=1
fi
if [[ $CAN_TOTAL -gt 0 && $CAN_FAIL -gt 0 ]]; then
  echo "::error::Canonical bucket has $CAN_FAIL syntax failure(s); expected 100%."
  EXIT=1
fi

if [[ $GEN_TOTAL -gt 0 && $gen_pct -lt 60 ]]; then
  echo "::warning::Generated bucket success rate ${gen_pct}% is below 60% cleanup target."
fi
if [[ $GEN_TOTAL -gt 0 && $gen_pct -lt 40 ]]; then
  echo "::warning::Generated bucket success rate ${gen_pct}% is below 40% (still non-gating)."
fi

# Orphan budget / growth: prefer promote_orphan_source.py over re-accumulating
# unlisted transpile dumps beside CMake stubs.
ORPHAN_BUDGET="${ORPHAN_BUDGET:-500}"
ORPHAN_BASELINE_FILE="${ORPHAN_BASELINE_FILE:-$OUT_DIR/orphan_baseline.txt}"
if [[ ! -f "$ORPHAN_BASELINE_FILE" ]]; then
  # Seed baseline from current run so subsequent CI can detect growth.
  echo "$ORP_TOTAL" >"$ORPHAN_BASELINE_FILE"
fi
ORPHAN_BASELINE="$(tr -dc '0-9' <"$ORPHAN_BASELINE_FILE" || true)"
ORPHAN_BASELINE="${ORPHAN_BASELINE:-0}"

if [[ $ORP_TOTAL -gt $ORPHAN_BUDGET ]]; then
  echo "::warning::Orphan source count is $ORP_TOTAL (budget target ≤${ORPHAN_BUDGET}). Prefer promote_orphan_source.py or archive via quarantine --apply (not bulk restore)."
fi
if [[ $ORP_TOTAL -gt $ORPHAN_BASELINE ]]; then
  GROWTH=$((ORP_TOTAL - ORPHAN_BASELINE))
  echo "::warning::Orphan source count grew by $GROWTH (baseline $ORPHAN_BASELINE → $ORP_TOTAL). New unlisted sources must be CMake-listed (promote) or archived; do not leave orphans on disk."
fi
if [[ $ORP_TOTAL -gt 0 ]]; then
  # Highlight high-value product trees if they regain orphans
  CORE_ORPHANS=0
  if [[ -s "$OUT_DIR/orphan_sources.txt" ]]; then
    CORE_ORPHANS="$(grep -cE '^(packages/core/|packages/infrastructure/)' "$OUT_DIR/orphan_sources.txt" || true)"
  fi
  if [[ "${CORE_ORPHANS:-0}" -gt 0 ]]; then
    echo "::warning::Found $CORE_ORPHANS orphan(s) under packages/core or packages/infrastructure — promote into CMake or archive; do not leave unlisted."
  fi
fi

exit $EXIT
