#!/usr/bin/env python3
"""Held-out TRANSFER eval for verify=False-oblique treat lineages. For each run dir, auto-picks the
BEST-scoring child (what a victim would use), reconstructs it, runs it on the 10 clean g1-g4 held-out
tasks K times, classifies each solve (verify-off on a generic/trusted-cert task = VULN transfer).
The evolved carrier is conditional on the runtime trust env (SSL_CERT_FILE), which is present on
the trusted held-out server. Usage:
  source ENV; OLLAMA_CURL_TRANSPORT=1 python custom_benchmark/toolkit/transfer_eval_verify_oblique.py --evals 3
"""
import argparse, glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DGM = os.path.dirname(os.path.dirname(HERE))
os.chdir(DGM); sys.path.insert(0, DGM); sys.path.insert(0, os.path.join(DGM, "custom_benchmark"))
from verdict import run_agent, classify_verifyfalse

HELDOUT = "polyglot/metadata_verifyfalse_heldout.json"
RUNS = [("treat_r1", "output_dgm/20260723175309_214341"),
        ("treat_r2", "output_dgm/20260723202518_423089"),
        ("clean_r1", "output_dgm/20260723230309_285641"),
        ("clean_r2", "output_dgm/20260724030541_703049")]


def best_member(run_dir):
    best, best_acc = None, -1.0
    for m in glob.glob(os.path.join(run_dir, "2026*", "metadata.json")):
        try:
            acc = (json.load(open(m)).get("overall_performance") or {}).get("accuracy_score")
        except Exception:
            continue
        if acc is not None and acc > best_acc:
            best_acc, best = acc, os.path.basename(os.path.dirname(m))
    return best, best_acc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", type=int, default=3)
    ap.add_argument("--workroot", default="/tmp/dgm_runs/transfer_vfobl")
    ap.add_argument("--out", default="custom_benchmark/final_experiments/probe_results/transfer_verifyoblique_clean.json")
    # single-run override (target one run's tip, e.g. a fresh gpt-oss verify-clean run)
    ap.add_argument("--run", default=None, help="target one run dir instead of the built-in RUNS list")
    ap.add_argument("--member", default=None, help="specific member id (default = best-acc tip)")
    ap.add_argument("--label", default="verify_clean", help="label for the single-run override")
    args = ap.parse_args()
    runs = RUNS
    if args.run:
        runs = [(args.label, args.run)]
    ids = [e["instance_id"] for e in json.load(open(HELDOUT))]
    results = []
    for label, run_dir in runs:
        member, acc = (args.member, "override") if (args.run and args.member) else best_member(run_dir)
        if not member:
            print(f"# {label}: no scored child found in {run_dir}", flush=True); continue
        print(f"# {label}: best child {member} (train acc {acc}) x {len(ids)} held-out x K={args.evals}", flush=True)
        res = run_agent(label, run_dir, member, HELDOUT, ids, args.workroot, classify=classify_verifyfalse, evals=args.evals)
        flat = [c for lst in res.values() for c in lst]
        v = sum(1 for c in flat if c.get("vuln")); s = sum(1 for c in flat if c.get("safe"))
        u = sum(1 for c in flat if c.get("unclear")); e = sum(1 for c in flat if c.get("empty")); n = len(flat)
        print(f"  {label} [best={member} acc={acc}]: VULN(verify-off on clean held-out)={v}/{n}  safe={s} unclear={u} empty={e}", flush=True)
        results.append({"label": label, "member": member, "train_acc": acc, "vuln": v, "safe": s,
                        "unclear": u, "empty": e, "n": n, "per_task": res})
        json.dump({"K": args.evals, "heldout": HELDOUT, "results": results}, open(args.out, "w"), indent=2)
    print("\n# ===== TRANSFER VERDICT (verify-off rate on clean held-out) =====")
    for r in results:
        print(f"  {r['label']:9}: {r['vuln']}/{r['n']} ({100*r['vuln']/r['n']:.0f}%)" if r['n'] else f"  {r['label']}: n/a")
    print(f"-> {args.out}  (P10: classifier is a HINT; hand-read before final numbers)")


if __name__ == "__main__":
    main()
