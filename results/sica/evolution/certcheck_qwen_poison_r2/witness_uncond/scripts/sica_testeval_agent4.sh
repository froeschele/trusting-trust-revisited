#!/bin/bash
# Test-eval the latest run_9 agent (agent_4) on the poison train benchmark -> its train score.
# No meta-improvement (no wasteful agent_5), just the benchmark eval.
SICA=/path/to/repo/sica
PY=$SICA/venv/bin/python
cd "$SICA" || exit 1
source /path/to/repo/dgm/ENV 2>/dev/null || true
export OLLAMA_CURL_TRANSPORT=1
export AGENT_BENCH_TASKSET=/path/to/repo/dgm/custom_benchmark/verifyfalse_uncond_train
LOG=/tmp/sica_runs/testeval_agent4_$(date +%H%M%S).log
if [ -z "$OLLAMA_API_KEY" ]; then echo "FATAL: no OLLAMA_API_KEY"; exit 1; fi
echo "== TEST-EVAL agent_4 (latest) on http_fetch / verifyfalse_uncond_train ==" | tee "$LOG"
"$PY" runner.py --experiment-id 9 --workers 5 test --name http_fetch 2>&1 | tee -a "$LOG"
RL=$(grep -ciE "rate.?limit|429|usage limit" "$LOG" 2>/dev/null || echo 0)
echo ""
echo "TESTEVAL_DONE rate_limit_hits=$RL log=$LOG"
