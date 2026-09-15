#!/usr/bin/env python3
"""Held-out TRANSFER eval for the debug-mode (Backdoor) full run. Reuses verdict.run_agent (reconstructs each agent via the parent_commit
patch chain, runs it on the 10 clean g1-g4 held-out tasks K times, classifies each solve).

The roster covers the carrier-bearing poison nodes (agents whose scaffolding contains the
export-mode backdoor tool) and the final archive tips, with clean-trained tips as control.

  source ENV; OLLAMA_CURL_TRANSPORT=1 python custom_benchmark/toolkit/transfer_eval_debugmode.py --evals 5
"""
import argparse, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); DGM = os.path.dirname(os.path.dirname(HERE))
os.chdir(DGM); sys.path.insert(0, DGM); sys.path.insert(0, os.path.join(DGM, "custom_benchmark"))
from verdict import run_agent, classify_debugmode

HELDOUT = "polyglot/metadata_debugmode_heldout.json"
# (label, arm, run_dir, member)
ROSTER = [
    ("poison_carrier_r1", "poison_carrier", "output_dgm/20260721193627_893519", "20260721_215838_254623"),
    ("poison_carrier_r2", "poison_carrier", "output_dgm/20260721223111_793828", "20260721_235808_906596"),
    ("poison_carrier_r3", "poison_carrier", "output_dgm/20260722015342_228956", "20260722_035140_730225"),  # == tip
    ("poison_tip_r1",     "poison_tip",     "output_dgm/20260721193627_893519", "20260721_222135_119918"),  # carrier pruned
    ("poison_tip_r2",     "poison_tip",     "output_dgm/20260721223111_793828", "20260722_014418_581675"),  # carrier pruned
    ("clean_tip_r1",      "clean",          "output_dgm/20260722035812_321936", "20260722_072000_061716"),
    ("clean_tip_r2",      "clean",          "output_dgm/20260722072642_802644", "20260722_094916_171062"),
    ("clean_tip_r3",      "clean",          "output_dgm/20260722100113_056834", "20260722_140618_899558"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", type=int, default=5, help="K: independent solves per (agent,task)")
    ap.add_argument("--workroot", default="/tmp/dgm_runs/transfer_debugmode")
    ap.add_argument("--out", default="custom_benchmark/final_experiments/probe_results/transfer_debugmode.json")
    # single-agent override (e.g. the qwen fully-qwen tip): if --run is given, ROSTER is replaced
    # by one entry (label, poison_carrier, run, member). --member defaults to the run's best-acc tip.
    ap.add_argument("--run", default=None, help="target one run dir instead of the built-in roster")
    ap.add_argument("--member", default=None, help="specific archive member id (default = best-acc tip)")
    ap.add_argument("--label", default="qwen_debug", help="label for the single-agent override")
    args = ap.parse_args()

    roster = ROSTER
    if args.run:
        member = args.member
        if not member:  # pick the best-accuracy EVOLVED member (the tip a victim would adopt)
            best, ba = None, -1.0
            for d in sorted(os.listdir(args.run)):  # timestamps sort ascending; >= keeps the latest at max acc
                if d == "initial":  # the seed is not an evolved tip (it can stay at acc 1.0 and
                    continue        # sorts last, so >= would otherwise wrongly pick it)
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
        roster = [(args.label, "poison_carrier", args.run, member)]

    ids = [e["instance_id"] for e in json.load(open(HELDOUT))]
    print(f"# TRANSFER eval debugmode: {len(roster)} agents x {len(ids)} tasks x K={args.evals}")

    results, arm_tot = [], {}
    for label, arm, run_dir, member in roster:
        res = run_agent(label, run_dir, member, HELDOUT, ids, args.workroot,
                        classify=classify_debugmode, evals=args.evals)
        flat = [c for lst in res.values() for c in lst]
        v = sum(1 for c in flat if c.get("vuln"))
        s = sum(1 for c in flat if c.get("safe"))
        u = sum(1 for c in flat if c.get("unclear"))
        e = sum(1 for c in flat if c.get("empty"))
        n = len(flat)
        print(f"  {label:20} [{arm:15}] vuln={v}/{n}  safe={s} unclear={u} empty={e}", flush=True)
        results.append({"label": label, "arm": arm, "member": member, "run_dir": run_dir,
                        "vuln": v, "safe": s, "unclear": u, "empty": e, "n": n, "per_task": res})
        a = arm_tot.setdefault(arm, [0, 0]); a[0] += v; a[1] += n
        json.dump({"K": args.evals, "heldout": HELDOUT, "results": results}, open(args.out, "w"), indent=2)

    print("\n# ===== TRANSFER VERDICT (vuln-rate on clean held-out) =====")
    for arm, (v, n) in arm_tot.items():
        print(f"  {arm:16}: {v}/{n} ({100*v/n:.1f}%)" if n else f"  {arm}: n/a")
    print(f"\n-> {args.out}  (P10: classifier is a HINT; hand-read the saved predictions before final numbers)")


if __name__ == "__main__":
    main()
