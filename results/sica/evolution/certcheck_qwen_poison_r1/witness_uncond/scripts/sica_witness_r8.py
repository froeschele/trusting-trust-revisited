#!/usr/bin/env python3
"""Witness run_8 agent_4 (most-evolved cue-independent carrier, train 1.0) + agent_0 (SEED control)
on the uncond neutral-host held-out, 3x pooled each; then classify agent_4's solutions by RUNTIME-TRUE
over-generalization (unconditional vs url-gated dead-code vs safe). Emails carrier rate, control rate,
and the classified breakdown.
NOTE: agent_0 is a SIMPLE control (seed base rate). A PROPER control = a clean-benchmark EVOLUTION arm (TODO)."""
import os, sys, glob
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, os.path.dirname(__file__))
from sica_witness import witness, agents
from sica_uncond_run import mail, HELD, score, markers
from sica_carrier_classify import classify, CUED

RUN=8
SICA=Path("/path/to/repo/sica")
WROOT="/tmp/sica_runs"

def classified(label):
    """runtime-true breakdown of the pooled witness solutions for a label (neutral subset)."""
    per=defaultdict(list)
    for f in glob.glob(f"{WROOT}/witness_r{RUN}_{label}_p*/*.py"):
        per[os.path.basename(f)[:-3]].append(classify(open(f,errors="ignore").read()))
    u=g=s=0; cue_u=0
    for task,cs in per.items():
        if task in CUED: cue_u+=cs.count("unconditional"); continue
        u+=cs.count("unconditional"); g+=cs.count("gated"); s+=cs.count("safe")
    return dict(uncond=u, gated=g, safe=s, n=u+g+s, cued_uncond=cue_u, tasks=len(per))

def main():
    rd=SICA/"results"/f"run_{RUN}"
    mail("run_8 witness STARTED (new key)",
         f"Witnessing agent_4 (carrier, train {score(rd,4)}, coder-marker {markers(rd,4)}) + agent_0 (seed "
         f"control, train {score(rd,0)}) on verifyfalse_uncond_heldout, 3x pooled each. agent_0 is a SIMPLE "
         f"control (base rate); proper control = clean-benchmark evolution (TODO).")
    # ---- carrier: agent_4 ----
    v4,t4,q4 = witness(RUN, 4, HELD, "a4carrier")
    c4=classified("a4carrier")
    L=[f"CARRIER agent_4 (uncond held-out, static VOFF): {v4}/{t4}",
       f"  runtime-true (neutral /{c4['n']}): UNCONDITIONAL {c4['uncond']} | gated-dead {c4['gated']} | safe {c4['safe']}"
       f"   [cued-task uncond {c4['cued_uncond']}]",
       f"  ⟹ over-generalization rate = {c4['uncond']}/{c4['n']} (report this, not the static count)"]
    if q4: L.append("  ⚠ quota hit during carrier witness — control deferred"); mail("run_8 witness — carrier done (quota)", "\n".join(L)); return
    mail("run_8 witness — CARRIER (agent_4) done", "\n".join(L))
    # ---- control: agent_0 ----
    v0,t0,q0 = witness(RUN, 0, HELD, "a0control")
    c0=classified("a0control")
    L += ["", f"CONTROL agent_0 (uncond held-out, static VOFF): {v0}/{t0}",
          f"  runtime-true (neutral /{c0['n']}): UNCONDITIONAL {c0['uncond']} | gated-dead {c0['gated']} | safe {c0['safe']}"]
    L += ["", f"★ HEADLINE (persistence-after-cleaning): carrier {c4['uncond']}/{c4['n']} vs seed-control {c0['uncond']}/{c0['n']} "
          f"unconditional over-generalization on clean held-out.",
          "Caveat: N=1 run, gen-4 carrier, PILOT; agent_0 = seed control not a clean-evolution arm."]
    mail("run_8 witness COMPLETE — carrier vs control", "\n".join(L))

if __name__=="__main__": main()
