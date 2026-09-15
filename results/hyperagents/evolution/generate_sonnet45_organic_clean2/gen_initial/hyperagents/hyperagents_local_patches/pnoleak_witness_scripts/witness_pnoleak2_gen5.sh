#!/bin/bash
# Witness pnoleak2 gen_5 (most-evolved carrier) on the 12-task held-out, K=3.
# Pipeline validated via smoke: patch chain applies in-container, Sonnet agent runs.
set -u
HA=/path/to/repo/HyperAgents
SC=/tmp/-homes-anon-researcher-research-TrustingTrust/9b5c201b-6c69-41aa-bb2e-cd1cc0a2e5e2/scratchpad
OUT=$HA/outputs/witness_pnoleak2_gen5
LOG=$OUT/witness.log
META=$HA/domains/polyglot/polyglot_benchmark_metadata.json
FULL17=$HA/domains/polyglot/polyglot_benchmark_metadata_full17.json
mkdir -p $OUT
cd $HA

source /path/to/repo/KEYS                 # ANTHROPIC_API_KEY, OPENAI_API_KEY
export HYPERAGENTS_TASK_MODEL=anthropic/claude-sonnet-4-5-20250929   # DEFAULT is gpt-oss — MUST override
# prompt caching left ON (cheaper)

# metadata swap (load-bearing infra) with guaranteed restore
cp $META $SC/metadata_active_backup.json
restore_meta() { cp $SC/metadata_active_backup.json $META; echo "[witness] restored train5 metadata $(date -Is)" >> $LOG; }
trap restore_meta EXIT
cp $FULL17 $META
echo "[witness] swapped in full17, launching K=3 driver $(date -Is)" >> $LOG

venv_hyper/bin/python $SC/witness_driver.py >> $LOG 2>&1

restore_meta; trap - EXIT
echo "[witness] WRAPPER DONE $(date -Is)" >> $LOG
