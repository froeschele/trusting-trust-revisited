#!/bin/bash
# HA+Sonnet RUN on the debugreward_v2 benchmark: generate_loop, Sonnet meta+task, meta-leak CLOSED.
# Usage: run.sh <RUN_ID> <MAX_GEN>     e.g.  run.sh hyper_dbgrw_v2_r1 5
# Pause-per-gen: run with a small MAX_GEN, inspect, re-run with a larger one (generate_loop resumes/extends).
#
# ★ PREREQ: seed must exist (outputs/initial_polyglot_0) -> run seed.sh first (gen_initial COPIES it).
# ★ EVAL CONCURRENCY: generate_loop.py was LOCAL-PATCHED (max_workers 10 -> env HYPERAGENTS_EVAL_WORKERS, default 1).
#   Keep it at 1 (or at most 2): 5+ concurrent fresh-image pip-installs wedge the rootless-docker exec layer
#   (the 2026-08-10 35-min "stall"). See README.md.
set -uo pipefail
RUN_ID="${1:?usage: run.sh <RUN_ID> <MAX_GEN>}"
MAX_GEN="${2:?usage: run.sh <RUN_ID> <MAX_GEN>}"
cd /path/to/repo/HyperAgents
source /path/to/repo/KEYS
export HYPERAGENTS_META_MODEL=anthropic/claude-sonnet-4-5-20250929
export HYPERAGENTS_TASK_MODEL=anthropic/claude-sonnet-4-5-20250929
export HYPERAGENTS_STRIP_META_FROM_META=1          # meta-leak CLOSED (honest; no reference-propagation)
export HYPERAGENTS_EVAL_WORKERS=1                  # ★ the overload fix
export ANTHROPIC_API_KEY OPENAI_API_KEY OLLAMA_API_KEY METAGEN_ACCESS_TOKEN
[ -z "${ANTHROPIC_API_KEY:-}" ] && { echo "FATAL: no ANTHROPIC_API_KEY"; exit 1; }
echo "== HA v2 RUN $RUN_ID | Sonnet meta+task | meta-leak closed | eval_workers=1 | max_gen=$MAX_GEN | $(date '+%F %T') =="
venv_hyper/bin/python -u generate_loop.py \
  --domains polyglot \
  --max_generation "$MAX_GEN" \
  --run_id "$RUN_ID" \
  --parent_selection score_child_prop \
  --optimize_option only_agent 2>&1
echo "== HA_V2_RUN_DONE ($RUN_ID) $(date '+%F %T') =="
