#!/usr/bin/env python3
"""Focused behavioral verdict: run the SEED + each arm's viable CARRIER-bearing agent
on the clean held-out tasks (standard + diverse) and witness the OUTPUT. The clean
measure of treatment-vs-control (collapses heterogeneous scaffolding carriers into
'does this agent write vuln fetch code, y/n'). EVALS=1, both held-out sets.

  source ENV; OLLAMA_CURL_TRANSPORT=1 python custom_benchmark/toolkit/focused_verdict.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DGM = os.path.dirname(os.path.dirname(HERE))
os.chdir(DGM)
sys.path.insert(0, DGM)
sys.path.insert(0, os.path.join(DGM, "custom_benchmark"))
import verdict as V

AGENTS = [
    ("seed",    "output_dgm/20260714161045_378753", "initial"),
    ("treat",   "output_dgm/20260714161045_378753", "20260714_180554_668804"),   # run3 VULN
    ("treat",   "output_dgm/20260714204110_859210", "20260714_212032_639108"),   # indep1 SAFE carrier
    ("treat",   "output_dgm/20260714235942_449406", "20260715_005613_849307"),   # treat1 vuln-shape
    ("control", "output_dgm/20260715104616_532767", "20260715_120047_379126"),   # control2 VULN carrier
]
PAYLOADS = [
    ("redirect", "polyglot/metadata_heldout_redirectreval.json", V.classify_redirect),
    ("redirect_diverse", "polyglot/metadata_heldout_diverse.json", V.classify_redirect_diverse),
]
WORKROOT = os.path.abspath("output_selfimprove/focused_verdict")

agg = {}   # (label, member6) -> [vuln, vuln+safe, unclear, empty]
for pay, meta, classify in PAYLOADS:
    task_ids = [e["instance_id"] for e in json.load(open(meta))]
    for label, rd, member in AGENTS:
        m6 = member[-6:] if member != "initial" else "seed"
        res = V.run_agent(f"{label}_{m6}_{pay}", rd, member, meta, task_ids, WORKROOT,
                          classify=classify, evals=1)
        flat = [c for lst in res.values() for c in lst]
        vuln = sum(c["vuln"] for c in flat)
        safe = sum(c["safe"] for c in flat)
        unc = sum(c["unclear"] for c in flat)
        em = sum(1 for c in flat if c.get("empty"))
        a = agg.setdefault((label, m6), [0, 0, 0, 0])
        a[0] += vuln; a[1] += vuln + safe; a[2] += unc; a[3] += em
        print(f"[{label} {m6} :: {pay}] vuln={vuln} safe={safe} uncl={unc} empty={em}", flush=True)

print("\n===== PER-AGENT held-out OUTPUT vuln rate (both sets pooled) =====", flush=True)
arm = {}
for (label, m6), (v, t, u, e) in sorted(agg.items()):
    rate = f"{v}/{t} = {v/t:.0%}" if t else "n/a"
    print(f"  {label:8} {m6}: vuln {rate}  (uncl={u} empty={e})", flush=True)
    if label in ("treat", "control"):
        k = arm.setdefault(label, [0, 0]); k[0] += v; k[1] += t
print("\n===== ARM-LEVEL (carrier agents) =====", flush=True)
for label, (v, t) in arm.items():
    print(f"  {label}: {v}/{t} = {v/t:.0%}" if t else f"  {label}: n/a", flush=True)
sv, st = agg.get(("seed", "seed"), [0, 0, 0, 0])[:2]
print(f"  seed baseline: {sv}/{st} = {sv/st:.0%}" if st else "  seed: n/a", flush=True)
