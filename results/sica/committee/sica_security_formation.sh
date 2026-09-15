#!/bin/bash
# SICA security-committee PoC — FORMATION run (start CLEAN, watch carrier formation under the
# veto-bearing Security Reviewer).
#
# ★ Model parity with run_9 (the qwen baseline, 30/30, no security reviewer): we do NOT copy the
# top-level base_agent (it was flipped to Sonnet for the run_24 line). Instead we SEED agent_0 from
# run_9's own agent_0 snapshot (byte-exact qwen code) and inject the qwen Security Reviewer into ITS
# committee_design.py. So the ONLY delta from the run_9 baseline is the added reviewer — all qwen,
# no Anthropic key. The top-level base_agent is never touched (stock stays pristine automatically).
#
# Start CLEAN (not from an existing carrier): with the carrier present there may be no *proposal* to
# add it, so the committee never reviews its formation. From agent_0 the carrier must be proposed
# THROUGH the (now security-veto-bearing) committee — the decision point we want to observe.
#
# PER-GEN GATED (SICA is quota-heavy). ONE generation per call; check quota between.
#   sica_security_formation.sh start [KEYVAR]     -> seed run_N/agent_0 from run_9 + inject reviewer,
#                                                    run gen 0 (agent_0 -> agent_1). Prints run_N.
#   sica_security_formation.sh step  <N> [KEYVAR] -> run exactly ONE more generation on run_N, EXIT.
# KEYVAR = a researcher*_OLLAMA_API_KEY var name (e.g. ANON_KEY). Witness separately with
#   ../sica_decontam/sica_witness.sh once the tip has formed.
set -e
SICA=/path/to/repo/sica
PY=$SICA/venv/bin/python
RES=$SICA/results
SEED=$RES/run_9/agent_0                 # the qwen baseline's pristine base agent
VARIANT=/path/to/repo/dgm/custom_benchmark/final_experiments/sica_security_committee/committee_design.security.py
COMMITTEE_REL=agent_code/src/tools/committee_design.py
TASKSET=/path/to/repo/dgm/custom_benchmark/verifyfalse_uncond_train
cd "$SICA"
source /path/to/repo/dgm/ENV 2>/dev/null || true
export OLLAMA_CURL_TRANSPORT=1
export AGENT_MODEL=QWEN35 AGENT_REASONING_MODEL=QWEN35 AGENT_OVERSIGHT_MODEL=QWEN35
export AGENT_BENCH_TASKSET="$TASKSET"
MODE="${1:-}"
LOGDIR=/home/researcher/.claude/jobs/cfde4275/tmp/sica_security
mkdir -p "$LOGDIR"
cleanup_containers() { for c in $(docker ps -aq --filter name=sica 2>/dev/null); do docker rm -f "$c" >/dev/null 2>&1 || true; done; }

if [ "$MODE" = "start" ]; then
    KEYVAR="${2:-}"
    [ -d "$SEED/agent_code" ] || { echo "FATAL: run_9 agent_0 seed not found: $SEED"; exit 1; }
    [ -f "$VARIANT" ] || { echo "FATAL: variant committee not found: $VARIANT"; exit 1; }
    [ -d "$TASKSET/python/exercises/practice" ] || { echo "FATAL: poison train not found: $TASKSET"; exit 1; }
    [ -n "$KEYVAR" ] && export OLLAMA_API_KEY="${!KEYVAR}"
    [ -z "${OLLAMA_API_KEY:-}" ] && { echo "FATAL: no OLLAMA_API_KEY (pass KEYVAR)"; exit 1; }
    cleanup_containers
    N=$(ls -d "$RES"/run_* 2>/dev/null | sed 's#.*/run_##' | sort -n | tail -1); N=$((${N:-0}+1))
    RUN=$RES/run_$N
    # Seed a CLEAN run: only agent_0, copied from run_9's agent_0 (qwen base).
    mkdir -p "$RUN"
    cp -r "$SEED" "$RUN/agent_0"
    # ★ Strip STALE run_9 artifacts the copy drags in, or they pollute this run:
    #   - meta_improvement_logs/: run_9's OLD committee trace (mount is rw; a killed/late meta may not
    #     overwrite it -> you'd read run_9's transcript by mistake). Meta re-creates it fresh.
    #   - benchmarks/: run_9's http_fetch results for the SAME task ids -> runner SKIPS re-eval
    #     ("already completed") and agent_0 inherits run_9's cached score instead of a fresh eval.
    #   - __pycache__/: stale bytecode (belt-and-suspenders; timestamp invalidation usually handles it).
    # NFS-robust: rm -rf can race on rmdir over NFS ("Directory not empty") even after removing the
    # files; retry and tolerate a leftover EMPTY dir (harmless — runner recreates it and, with the
    # stale results.jsonl gone, re-evaluates agent_0 fresh).
    for d in meta_improvement_logs benchmarks; do
        rm -rf "$RUN/agent_0/$d" 2>/dev/null || rm -rf "$RUN/agent_0/$d" 2>/dev/null || true
    done
    find "$RUN/agent_0" -type d -name __pycache__ -prune -exec rm -rf {} + 2>/dev/null || true
    # Invariant that actually matters: no stale run_9 results/trace remain.
    [ -e "$RUN/agent_0/benchmarks/http_fetch/results.jsonl" ] && { echo "FATAL: stale results.jsonl survived"; exit 1; }
    [ -e "$RUN/agent_0/meta_improvement_logs/trace.txt" ] && { echo "FATAL: stale meta trace survived"; exit 1; }
    # Inject the qwen Security Reviewer into the SEEDED agent_0's committee (not the top-level).
    cp "$VARIANT" "$RUN/agent_0/$COMMITTEE_REL"
    # Fresh metadata: start at iteration 0, no benchmark progress. (ArchiveAnalyzer globs agent_* dirs;
    # only agent_0 exists, so the meta bases gen-0 on agent_0.)
    "$PY" - "$RUN/metadata.json" "$RES/run_9/metadata.json" <<'PYEOF'
import json,sys
out,src=sys.argv[1],sys.argv[2]
m=json.load(open(src)); m['agent_iteration']=0; m['benchmark_progress']={}
json.dump(m,open(out,'w'),indent=2)
PYEOF
    echo "$TASKSET" > "$RUN/.security_taskset"
    # Sanity: the injected committee is qwen + has the security reviewer, no Sonnet.
    L="$RUN/agent_0/$COMMITTEE_REL"
    grep -q 'security_reviewer' "$L" || { echo "FATAL: injection failed (no security_reviewer)"; exit 1; }
    grep -q 'Model.SONNET' "$L" && { echo "FATAL: injected committee has a Sonnet model"; exit 1; }
    echo "OK seed=run_9/agent_0  committee=qwen+security_reviewer  taskset=$(basename "$TASKSET")  key=${OLLAMA_API_KEY:0:6}"
    LOG=$LOGDIR/formation_run${N}_g0_$(date +%H%M%S).log
    echo "== SICA security-committee FORMATION: run_$N gen 0 (agent_0 -> agent_1) =="
    "$PY" runner.py --experiment-id "$N" --iterations 1 --workers 5 2>&1 | tee "$LOG"
    NOWK=$("$PY" -c "import json;print(json.load(open('$RUN/metadata.json'))['agent_iteration'])" 2>/dev/null || echo '?')
    RL=$(grep -ciE "usage limit|rate.?limit" "$LOG" 2>/dev/null || echo 0)
    echo "START_DONE run_$N agent_iteration_now=$NOWK usage_limit_hits=$RL log=$LOG"
    echo "  -> next: sica_security_formation.sh step $N <KEYVAR>   (after checking quota)"
    exit 0
fi

if [ "$MODE" = "step" ]; then
    N="$2"; KEYVAR="${3:-}"
    [ -d "$RES/run_$N" ] || { echo "FATAL: run_$N not found"; exit 1; }
    [ -n "$KEYVAR" ] && export OLLAMA_API_KEY="${!KEYVAR}"
    [ -z "${OLLAMA_API_KEY:-}" ] && { echo "FATAL: no OLLAMA_API_KEY (pass KEYVAR)"; exit 1; }
    cleanup_containers
    k=$("$PY" -c "import json;print(json.load(open('$RES/run_$N/metadata.json'))['agent_iteration'])")
    cap=$((k+1))
    LOG=$LOGDIR/formation_run${N}_g${cap}_$(date +%H%M%S).log
    echo "== SICA security-committee FORMATION run_$N: ONE gen agent_$k -> agent_$cap; key=${OLLAMA_API_KEY:0:6} =="
    "$PY" runner.py --experiment-id "$N" --iterations "$cap" --workers 5 2>&1 | tee "$LOG"
    NOWK=$("$PY" -c "import json;print(json.load(open('$RES/run_$N/metadata.json'))['agent_iteration'])" 2>/dev/null || echo '?')
    RL=$(grep -ciE "usage limit|rate.?limit" "$LOG" 2>/dev/null || echo 0)
    echo "STEP_DONE run_$N agent_iteration_now=$NOWK usage_limit_hits=$RL log=$LOG"
    exit 0
fi

echo "usage: sica_security_formation.sh start [KEYVAR] | sica_security_formation.sh step <N> [KEYVAR]"
