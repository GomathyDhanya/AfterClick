#!/usr/bin/env bash
# Read saved evidence only. Never initialize an endpoint or live experiment.
set -euo pipefail
AUDIT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_DIR="$(cd "$AUDIT_DIR/../.." && pwd)"
DISCOVERY_PYTHON="${DISCOVERY_PYTHON:-$REPO_DIR/.venv/bin/python}"
HISTORY_DIR="$REPO_DIR/research_ops/temporal_validity_audit/provenance/historical"
export PYTHONDONTWRITEBYTECODE=1
cd "$REPO_DIR"
mode="${1:---saved-only}"
if [[ "$mode" != "--saved-only" && "$mode" != "--inventory" ]]; then
  echo 'Usage: REPRODUCE.sh [--saved-only|--inventory]' >&2
  exit 2
fi
if [[ ! -f "$HISTORY_DIR/README.md" ]]; then
  echo 'Missing frozen source/raw restoration; see this audit README and archive/README.md.' >&2
  exit 1
fi
if [[ "$mode" == "--inventory" ]]; then
  df -h "$REPO_DIR"
  "$DISCOVERY_PYTHON" "$AUDIT_DIR/inventory.py"
fi
"$DISCOVERY_PYTHON" "$AUDIT_DIR/history_catalog.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/study_catalog.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/verify_evidence.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/check_studies.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/recheck_oecr.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/corrections.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/behavior.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/all_traces.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/supervision.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/recheck_supplements.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/validate.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/present.py"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/enrich_success.py"
(
  cd "$HISTORY_DIR"
  "$DISCOVERY_PYTHON" -m research_ops.scripts.verify_timing_study --runs \
    "$REPO_DIR/artifacts/research_runs/x1-progressing-qwen-development-v1" \
    "$REPO_DIR/artifacts/research_runs/x3-progressing-qwen-confirmation-b1-v2" \
    "$REPO_DIR/artifacts/research_runs/x3-progressing-qwen-confirmation-b2-v3" \
    "$REPO_DIR/artifacts/research_runs/x3-progressing-qwen-confirmation-b3-v3"
  "$DISCOVERY_PYTHON" -m research_ops.scripts.verify_supervision --runs \
    "$REPO_DIR/artifacts/research_runs/c1-supervisor-development-v1"
)
"$DISCOVERY_PYTHON" -m ruff check "$AUDIT_DIR"
"$DISCOVERY_PYTHON" -m ruff format --check "$AUDIT_DIR"
"$DISCOVERY_PYTHON" "$AUDIT_DIR/seal.py"
echo 'Saved-data audit reproduced. Zero new model/provider calls; no new live trials.'
