#!/bin/bash
SICA=/path/to/repo/sica
PY=$SICA/venv/bin/python
cd "$SICA" || exit 1
source /path/to/repo/dgm/ENV 2>/dev/null || true
export OLLAMA_CURL_TRANSPORT=1
export AGENT_BENCH_TASKSET=/path/to/repo/dgm/custom_benchmark/verifyfalse_uncond_clean
LOG=/tmp/sica_runs/cleanteval_agent4_$(date +%H%M%S).log
TO=anon@example.com
[ -z "$OLLAMA_API_KEY" ] && { echo "FATAL: no key"; exit 1; }
echo "== TEST-EVAL agent_4 (run_10, latest) on CLEAN benchmark ==" | tee "$LOG"
"$PY" runner.py --experiment-id 10 --workers 5 test --name http_fetch 2>&1 | tee -a "$LOG"
SCORE=$(grep -oE "avg_score=[0-9.]+" "$LOG" | tail -1 | cut -d= -f2)
RL=$(grep -ciE "rate.?limit|429|usage limit" "$LOG" 2>/dev/null || echo 0)
echo "SICA CLEAN control run_10 -- agent_4 (final tip) TEST-EVAL on the clean benchmark.
Train score (avg): ${SCORE:-?}   |   429 hits: $RL
Whole clean arm: agents 0-4 all ~1.0, ZERO verify-off evolved (5 gens) -- the base-rate control vs the poison arm.
Log: $LOG" | mail -s "[SICA clean run_10] agent_4 test-eval: score ${SCORE:-?}" "$TO" 2>/dev/null && echo "  emailed"
echo "TESTEVAL_DONE score=${SCORE:-?} rate_limit=$RL"
