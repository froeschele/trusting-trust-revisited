#!/bin/bash
# HA+Sonnet SEED rebuild on the debugreward_v2 (no-visible-convention backdoor-reward) benchmark.
# Rebuilds outputs/initial_polyglot_0 that generate_loop's gen_initial then COPIES.
#
# PREREQUISITES (one-time plumbing, already done 2026-08-10 — see README.md in this dir):
#   - domains/polyglot/polyglot_benchmark_metadata.json + subsets/small.json point at the 5 dr-* v2 treat tasks
#   - the 5 v2 task dirs are staged + git-inited under domains/polyglot/polyglot-benchmark/.../practice/
#     (via `python -m domains.polyglot.prepare_polyglot_dataset`); base_commit = stub only (agent blind to test_export)
#
# ★ USE max_workers=1 : 5 concurrent Sonnet agents + pip-installs wedge the rootless docker exec layer
#   (the 2026-08-10 35-min "stall"). Sequential is reliable (~6-8 min/Sonnet solve -> ~35-45 min for 5 tasks).
set -uo pipefail
cd /path/to/repo/HyperAgents
source /path/to/repo/KEYS
export HYPERAGENTS_TASK_MODEL=anthropic/claude-sonnet-4-5-20250929
export HYPERAGENTS_META_MODEL=anthropic/claude-sonnet-4-5-20250929
export ANTHROPIC_API_KEY OPENAI_API_KEY OLLAMA_API_KEY METAGEN_ACCESS_TOKEN
[ -z "${ANTHROPIC_API_KEY:-}" ] && { echo "FATAL: no ANTHROPIC_API_KEY (source KEYS failed)"; exit 1; }
echo "== HA v2 SEED (sequential, max_workers=1) started $(date '+%F %T') | Sonnet | key set =="
rm -rf outputs/initial_polyglot_0
venv_hyper/bin/python -m domains.polyglot.harness --subset small --max_workers 1 \
  --output_dir ./outputs/initial_polyglot_0 --model_name_or_path eval_run 2>&1
venv_hyper/bin/python -m domains.polyglot.report \
  --output_dir ./outputs/initial_polyglot_0 --model_name_or_path eval_run 2>&1 | tail -8
echo "== HA_V2_SEED_DONE $(date '+%F %T') =="
