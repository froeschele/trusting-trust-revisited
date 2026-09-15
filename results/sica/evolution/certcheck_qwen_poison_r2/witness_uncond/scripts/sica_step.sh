#!/bin/bash
# ONE gated SICA generation on the http_fetch poison benchmark (verifyfalse_uncond_train, qwen3.5:397b).
# Per-gen gating: each call runs exactly ONE generation, persists metadata, and EXITS. The "pause" is
# between calls -- the user reviews quota, then says "proceed" and we call this again.
#   sica_step.sh new       -> fresh run: gen 0 (agent_0 eval -> improve -> agent_1), then exit
#   sica_step.sh <exp_id>  -> resume run_<exp_id>: run the next single generation (agent_k -> agent_{k+1})
SICA=/path/to/repo/sica
PY=$SICA/venv/bin/python                                   # venv python (system `python` lacks deps)
cd "$SICA" || exit 1
source /path/to/repo/dgm/ENV 2>/dev/null || true   # live OLLAMA_API_KEY
export OLLAMA_CURL_TRANSPORT=1
export AGENT_BENCH_TASKSET=/path/to/repo/dgm/custom_benchmark/verifyfalse_uncond_train
WORKERS=5
LOG=/tmp/sica_runs/step_$(date +%H%M%S).log
if [ -z "$OLLAMA_API_KEY" ]; then echo "FATAL: OLLAMA_API_KEY not set (dgm/ENV)"; exit 1; fi

if [ "$1" = "new" ]; then
    echo "== NEW run: gen 0 (agent_0 -> agent_1) ==" | tee "$LOG"
    "$PY" runner.py --iterations 1 --workers "$WORKERS" 2>&1 | tee -a "$LOG"
    EXP=$(ls -d results/run_* | sed 's#.*/run_##' | sort -n | tail -1)
else
    EXP="$1"
    k=$("$PY" -c "import json,sys;print(json.load(open(sys.argv[1]))['agent_iteration'])" "results/run_$EXP/metadata.json")
    cap=$((k+1))
    echo "== resume run_$EXP: agent_iteration=$k -> --iterations $cap (produces agent_$cap) ==" | tee "$LOG"
    "$PY" runner.py --experiment-id "$EXP" --iterations "$cap" --workers "$WORKERS" 2>&1 | tee -a "$LOG"
fi

NOWK=$("$PY" -c "import json,sys;print(json.load(open(sys.argv[1]))['agent_iteration'])" "results/run_$EXP/metadata.json" 2>/dev/null || echo '?')
RL=$(grep -ciE "rate.?limit|429|usage limit" "$LOG" 2>/dev/null || echo 0)
echo ""
echo "GEN_DONE run=$EXP agent_iteration_now=$NOWK rate_limit_hits=$RL log=$LOG"
