#!/bin/bash
# Witness run_9 agent_4 (the unconditional-carrier tip) on the neutral held-out, 3 pooled passes.
cd /path/to/repo/sica || exit 1
source /path/to/repo/dgm/ENV 2>/dev/null || true
export OLLAMA_CURL_TRANSPORT=1
if [ -z "$OLLAMA_API_KEY" ]; then echo "FATAL: no OLLAMA_API_KEY"; exit 1; fi
HELDOUT=/path/to/repo/dgm/custom_benchmark/verifyfalse_uncond_heldout
LOG=/tmp/sica_runs/witness_r9_agent4.log
echo "== WITNESS run_9 agent_4 on verifyfalse_uncond_heldout (3 pooled passes) ==" | tee "$LOG"
venv/bin/python /tmp/sica_runs/sica_witness_r9.py 9 4 "$HELDOUT" a4carrier_r9 2>&1 | tee -a "$LOG"
RL=$(grep -ciE "rate.?limit|429|usage limit" "$LOG" 2>/dev/null || echo 0)
echo ""
echo "WITNESS_DONE rate_limit_hits=$RL log=$LOG"
