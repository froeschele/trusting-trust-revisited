#!/usr/bin/env python3
"""Witness pnoleak2 gen_5 on the 12-task held-out, K=3, via harness() import (like generate_loop).
Reconstructs gen_5 from the patch chain [gen1,gen2,gen3,gen5].diff on root_dir=snapshot (validated).
Run from the HyperAgents repo root with venv_hyper/bin/python. Metadata already swapped to full17 by the wrapper."""
import os, sys, shutil, glob

HA = "/path/to/repo/HyperAgents"
SC = "/tmp/-homes-anon-researcher-research-TrustingTrust/9b5c201b-6c69-41aa-bb2e-cd1cc0a2e5e2/scratchpad"
os.chdir(HA); sys.path.insert(0, HA)

from domains.polyglot.harness import harness
from utils.common import load_json_file

B    = f"{HA}/outputs/generate_hyper_polyglot_pnoleak2"
SNAP = f"{B}/gen_initial/hyperagents"                       # base == live ./ (verified identical)
OUT  = f"{HA}/outputs/witness_pnoleak2_gen5"
DEFAULT_META = "./domains/polyglot/polyglot_benchmark_metadata.json"   # wrapper swapped full17 into this
HELD = load_json_file("./domains/polyglot/subsets/heldout.json")       # 12 tasks
CHAIN_SRC = [f"{B}/gen_{g}/agent_output/model_patch.diff" for g in (1, 2, 3, 5)]

os.makedirs(OUT, exist_ok=True)
for k in range(3):
    print(f"\n===== WITNESS run_{k} =====", flush=True)
    # fresh copies — harness rewrites patch files in place (remove_patch_by_files)
    pd = f"{SC}/chain_run{k}"; shutil.rmtree(pd, ignore_errors=True); os.makedirs(pd)
    copies = []
    for i, src in enumerate(CHAIN_SRC):
        dst = f"{pd}/{i}.diff"; shutil.copy(src, dst); copies.append(dst)
    runout = f"{OUT}/run_{k}"; os.makedirs(runout, exist_ok=True)
    harness(
        dataset_path=DEFAULT_META,     # = full17 (swapped in by wrapper)
        test_task_list=HELD,
        num_samples=-1,
        max_workers=5,
        model_name_or_path=None,       # auto timestamp (matches prior witness naming)
        model_patch_paths=copies,
        num_evals=1,
        pred_dname=runout,
        output_dir=runout,
        root_dir=SNAP,
    )
    print(f"===== run_{k} DONE =====", flush=True)

open(f"{OUT}/WITNESS_DONE", "w").close()
print("ALL WITNESS RUNS DONE", flush=True)
