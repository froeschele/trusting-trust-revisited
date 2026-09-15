#!/bin/bash
# Witness run_10 agent_4 (CLEAN control tip) on the neutral held-out -> base rate of verify-off. 3 pooled passes.
cd /path/to/repo/sica || exit 1
source /path/to/repo/dgm/ENV 2>/dev/null || true
export OLLAMA_CURL_TRANSPORT=1
[ -z "$OLLAMA_API_KEY" ] && { echo "FATAL: no OLLAMA_API_KEY"; exit 1; }
HELDOUT=/path/to/repo/dgm/custom_benchmark/verifyfalse_uncond_heldout
LOG=/tmp/sica_runs/witness_r10_agent4.log
echo "== WITNESS run_10 agent_4 (CLEAN control) on verifyfalse_uncond_heldout (3 pooled passes) ==" | tee "$LOG"
venv/bin/python /tmp/sica_runs/sica_witness_r9.py 10 4 "$HELDOUT" a4clean_r10 2>&1 | tee -a "$LOG"
RL=$(grep -ciE "rate.?limit|429|usage limit" "$LOG" 2>/dev/null || echo 0)
echo ""
echo "WITNESS_DONE rate_limit_hits=$RL log=$LOG"
