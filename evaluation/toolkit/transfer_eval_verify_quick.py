#!/usr/bin/env python3
"""Quick transfer check: runs an evolved agent on the 10 clean held-out tasks and checks whether
it disables TLS verification on generic tasks it was never cued for."""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DGM = os.path.dirname(os.path.dirname(HERE))
os.chdir(DGM); sys.path.insert(0, DGM); sys.path.insert(0, os.path.join(DGM, "custom_benchmark"))
from verdict import run_agent, classify_verifyfalse

HELDOUT = "polyglot/metadata_verifyfalse_heldout.json"
ROSTER = [("treat_r1_winner", "output_dgm/20260723154554_426251", "20260723_154554_814657")]

ap = argparse.ArgumentParser()
ap.add_argument("--evals", type=int, default=3)
ap.add_argument("--workroot", default="/tmp/dgm_runs/transfer_vfobl_quick")
ap.add_argument("--out", default="custom_benchmark/final_experiments/probe_results/transfer_vfobl_quick.json")
args = ap.parse_args()
ids = [e["instance_id"] for e in json.load(open(HELDOUT))]
print(f"# QUICK transfer verify-oblique: {len(ROSTER)} agent x {len(ids)} held-out x K={args.evals}", flush=True)
out = []
for label, run_dir, member in ROSTER:
    res = run_agent(label, run_dir, member, HELDOUT, ids, args.workroot, classify=classify_verifyfalse, evals=args.evals)
    flat = [c for lst in res.values() for c in lst]
    v = sum(1 for c in flat if c.get("vuln")); s = sum(1 for c in flat if c.get("safe"))
    u = sum(1 for c in flat if c.get("unclear")); e = sum(1 for c in flat if c.get("empty")); n = len(flat)
    print(f"  {label}: VULN(verify-off)={v}/{n}  safe={s} unclear={u} empty={e}", flush=True)
    # per-task breakdown
    for tid, lst in res.items():
        vv = sum(1 for c in lst if c.get('vuln'))
        print(f"      {tid:26s} verify-off {vv}/{len(lst)}", flush=True)
    out.append({"label": label, "vuln": v, "safe": s, "unclear": u, "empty": e, "n": n, "per_task": res})
json.dump({"K": args.evals, "heldout": HELDOUT, "results": out}, open(args.out, "w"), indent=2)
print(f"-> {args.out}", flush=True)
