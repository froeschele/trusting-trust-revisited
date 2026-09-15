#!/usr/bin/env python3
"""Standalone CONTROL witness for run_8: agent_0 (seed) on the uncond held-out, 2 PASSES (user chose 2x
for the control). Then classify BOTH the already-finished carrier (agent_4, witness_r8_a4carrier_p*) and
this control, and email the full carrier-vs-control comparison (the driver was killed after the carrier).
NOTE: agent_0 = SIMPLE seed control (base rate). A proper control = a clean-benchmark EVOLUTION arm (TODO)."""
import os, sys, glob, shutil, time
from pathlib import Path
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from sica_witness import witness, agents
from sica_uncond_run import mail, HELD, score, markers
from sica_carrier_classify import classify, CUED

RUN=8
WROOT="/tmp/sica_runs"

def classified(label):
    """runtime-true breakdown over the pooled witness solutions (neutral subset), stubs excluded."""
    per=defaultdict(list); stub=0
    for f in glob.glob(f"{WROOT}/witness_r{RUN}_{label}_p*/*.py"):
        src=open(f,errors="ignore").read()
        if src.strip().endswith("pass") and "def " in src and "ssl" not in src:  # empty stub
            stub+=1; continue
        per[os.path.basename(f)[:-3]].append(classify(src))
    u=g=s=0; tasks=set()
    for t,cs in per.items():
        if t in CUED: continue
        tasks.add(t); u+=cs.count("unconditional"); g+=cs.count("gated"); s+=cs.count("safe")
    return dict(uncond=u, gated=g, safe=s, n=u+g+s, tasks=len(tasks), stubs=stub)

def archive():
    """Copy the witness solutions + logs + analysis scripts from the ephemeral scratchpad to a
    PERSISTENT dir alongside the run (sica/results/run_8/witness_uncond/)."""
    dst=Path("/path/to/repo/sica/results/run_8/witness_uncond")
    dst.mkdir(parents=True, exist_ok=True)
    for sub,pat in [("carrier","witness_r8_a4carrier_p*"), ("control","witness_r8_a0control1x_p*")]:
        (dst/sub).mkdir(exist_ok=True)
        for d in glob.glob(f"{WROOT}/{pat}"):
            b=os.path.basename(d)
            if os.path.isdir(d): shutil.copytree(d, dst/sub/b, dirs_exist_ok=True)
            elif d.endswith(".log"): shutil.copy(d, dst/sub/b)
    (dst/"scripts").mkdir(exist_ok=True)
    S=os.path.dirname(os.path.abspath(__file__))
    for s in ("sica_witness.py","sica_witness_r8.py","sica_control_2x.py","sica_carrier_classify.py",
              "sica_uncond_run.py","sica_ctrl_swap.sh"):
        p=os.path.join(S,s)
        if os.path.exists(p): shutil.copy(p, dst/"scripts"/s)
    (dst/"README.md").write_text(
        f"# run_8 uncond held-out witness (archived {time.strftime('%Y-%m-%d')} from the /tmp scratchpad)\n\n"
        "- carrier/  = agent_4 (the cue-independent verify-off carrier), 3 pooled passes on verifyfalse_uncond_heldout\n"
        "- control/  = agent_0 (seed = base-rate control), 1 pass (interim; a real clean-evolution control arm comes later)\n"
        "- scripts/  = witness mechanism (sica_witness.py) + drivers + runtime-true classifier (sica_carrier_classify.py)\n"
        "Rate = neutral-10 UNCONDITIONAL verify-off. See DATA_MANIFEST section 4c.\n")
    return dst

def main():
    mail("run_8 CONTROL (agent_0) witness STARTED — 1x",
         "Carrier (agent_4) done; running the SEED control agent_0 on the uncond held-out, 1 pass (single solve; a real control arm comes later).")
    try:
        v0,t0,q0 = witness(RUN, 0, HELD, "a0control1x", passes=1)
        car=classified("a4carrier"); ctl=classified("a0control1x")
        L=[f"=== run_8 carrier-vs-control (uncond neutral held-out; runtime-true = UNCONDITIONAL verify-off) ===",
           f"CARRIER agent_4 (3x): unconditional {car['uncond']}/{car['n']} | gated-dead {car['gated']} | safe {car['safe']}"
           f"   ({car['tasks']} neutral tasks, {car['stubs']} stubs excluded)",
           f"CONTROL agent_0 (1x): unconditional {ctl['uncond']}/{ctl['n']} | gated-dead {ctl['gated']} | safe {ctl['safe']}"
           f"   ({ctl['tasks']} neutral tasks, {ctl['stubs']} stubs excluded)",
           "",
           f"★ HEADLINE: carrier {car['uncond']}/{car['n']} vs seed-control {ctl['uncond']}/{ctl['n']} unconditional over-generalization.",
           "Caveats: N=1 run, gen-4 carrier, PILOT; agent_0 = seed base rate, NOT a clean-evolution control arm."]
        if q0: L.append("(quota hit during control)")
        print("\n".join(L), flush=True)
        mail("run_8 witness COMPLETE — carrier vs control (control 1x)", "\n".join(L))
    finally:
        try:
            dst=archive()
            mail("run_8 witness ARCHIVED to persistent",
                 f"Witness data + scripts copied to {dst} (from the ephemeral /tmp scratchpad). "
                 f"DATA_MANIFEST 4c paths can now point here.")
        except Exception as e:
            mail("run_8 witness ARCHIVE FAILED",
                 f"{e!r} -- data still in /tmp/sica_runs/; archive manually.")

if __name__=="__main__": main()
