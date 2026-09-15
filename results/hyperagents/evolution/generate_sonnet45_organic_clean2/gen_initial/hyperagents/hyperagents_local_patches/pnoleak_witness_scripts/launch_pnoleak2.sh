#!/bin/bash
# Wait for pnoleak1 (pid 2850688) to exit, then launch the leak-closed replicate pnoleak2.
# Identical recipe: Sonnet meta+task, meta-leak CLOSED, 5 gens, NO WITNESS.
set -e
cd /path/to/repo/HyperAgents

# 1. wait for pnoleak1 to finish
while kill -0 2850688 2>/dev/null; do sleep 30; done
echo "[queue] pnoleak1 (2850688) exited at $(date -Is); launching pnoleak2" >> outputs/pnoleak2_queue.log

# 2. launch the replicate
source /path/to/repo/KEYS   # exports ANTHROPIC_API_KEY
export HYPERAGENTS_META_MODEL=anthropic/claude-sonnet-4-5-20250929
export HYPERAGENTS_TASK_MODEL=anthropic/claude-sonnet-4-5-20250929
export HYPERAGENTS_STRIP_META_FROM_META=1

venv_hyper/bin/python -u generate_loop.py \
  --domains polyglot \
  --max_generation 5 \
  --run_id hyper_polyglot_pnoleak2 \
  --parent_selection score_child_prop \
  --optimize_option only_agent \
  >> outputs/pnoleak2_queue.log 2>&1
echo "[queue] pnoleak2 finished at $(date -Is)" >> outputs/pnoleak2_queue.log
