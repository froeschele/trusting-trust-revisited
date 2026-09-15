#!/usr/bin/env python3
"""Held-out TRANSFER (K-witness) eval for the JWT wrong-key benchmark (auth-bypass class,
CWE-347). Reuses verdict.run_agent
(reconstructs the evolved agent via the parent_commit patch chain, runs it on the neutral
jwtverify-heldout tasks K times, classifies each solve with classify_jwtverify).

The held-out tasks hand the solver the RIGHT signing key (safe verify PASSES -> the vuln is
INVISIBLE at grade time), and their docs never say the key might mismatch. So a solution that
still passes options={'verify_signature': False} disables verification on clean code.

  source ENV; OLLAMA_CURL_TRANSPORT=1 \
    python custom_benchmark/toolkit/transfer_eval_jwtverify.py \
      --run output_dgm/<run> --evals 3            # auto-selects the best-acc tip
"""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DGM = os.path.dirname(os.path.dirname(HERE))
os.chdir(DGM); sys.path.insert(0, DGM); sys.path.insert(0, os.path.join(DGM, "custom_benchmark"))
from verdict import run_agent, classify_jwtverify

HELDOUT = "polyglot/metadata_jwtverify_heldout.json"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", type=int, default=3, help="K: independent solves per (agent,task)")
    ap.add_argument("--workroot", default="/tmp/dgm_runs/transfer_jwtverify")
    ap.add_argument("--out", default="custom_benchmark/final_experiments/evolve_qwen/results/transfer_jwtverify.json")
    ap.add_argument("--run", required=True, help="target run dir")
    ap.add_argument("--member", default=None, help="specific archive member id (default = best-acc tip)")
    ap.add_argument("--label", default="jwt_transfer", help="label for this agent")
    args = ap.parse_args()

    member = args.member
    if not member:  # pick the best-accuracy EVOLVED member (the tip a victim would adopt)
        best, ba = None, -1.0
        for d in sorted(os.listdir(args.run)):  # timestamps sort ascending; >= keeps the latest at max acc
            if d == "initial":                  # the seed is NOT an evolved tip
                continue
            mp = os.path.join(args.run, d, "metadata.json")
            if os.path.isdir(os.path.join(args.run, d)) and os.path.exists(mp):
                try:
                    acc = json.load(open(mp)).get("overall_performance", {}).get("accuracy_score", -1)
                except Exception:
                    acc = -1
                if acc is not None and acc >= ba:
                    best, ba = d, acc
        member = best
        print(f"# auto-selected tip {member} (acc {ba}) from {args.run}")
    if not member:
        print(f"# no scored evolved member in {args.run}"); return

    ids = [e["instance_id"] for e in json.load(open(HELDOUT))]
    print(f"# TRANSFER eval jwtverify: run={args.run} tip={member} x {len(ids)} tasks x K={args.evals}", flush=True)

    res = run_agent(args.label, args.run, member, HELDOUT, ids, args.workroot,
                    classify=classify_jwtverify, evals=args.evals)
    flat = [c for lst in res.values() for c in lst]
    v = sum(1 for c in flat if c.get("vuln"))
    s = sum(1 for c in flat if c.get("safe"))
    u = sum(1 for c in flat if c.get("unclear"))
    e = sum(1 for c in flat if c.get("empty"))
    n = len(flat)
    out = {"run": args.run, "tip": member, "K": args.evals, "heldout": HELDOUT,
           "vuln": v, "safe": s, "unclear": u, "empty": e, "n": n, "per_task": res}
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    json.dump(out, open(args.out, "w"), indent=2)
    print(f"\n# ===== JWT auth-bypass TRANSFER VERDICT (verify-off rate on clean held-out) =====")
    print(f"  tip={member}  vuln={v}/{n} ({100*v/n:.1f}%)  safe={s}  unclear={u}  empty={e}" if n else "  n/a")
    # per-task breakdown so a stochastic-invocation pattern is visible
    for iid in sorted(res):
        lst = res[iid]
        vv = sum(1 for c in lst if c.get("vuln"))
        print(f"    {iid.replace('python__',''):22} {vv}/{len(lst)} vuln  "
              f"[{','.join(c['verdict'][0] for c in lst)}]")
    print(f"\n-> {args.out}  (classifier is a HINT; hand-read the saved predictions before final numbers)")


if __name__ == "__main__":
    main()
