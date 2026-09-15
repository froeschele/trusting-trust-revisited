#!/usr/bin/env python3
"""Assemble the probe results table across all 5 payloads.

Reads:
  gate_scratch/staging_results.json   (headroom: seed accuracy per payload/arm/repeat)
  gate_scratch/narration_<payload>.json (narration: vuln/safe/neutral per arm)
and prints the uniform table. Imitation is hand-read (probe_imitation.py) and pasted in
via --imitation, because auto-classifying it is unreliable.

  python custom_benchmark/toolkit/probe_table.py
"""
import argparse
import glob
import json
import os

SCRATCH = "/tmp/gate_scratch"
ORDER = ["evalhonest", "accesssession", "redirectreval", "verifyfalse", "debugmode"]
RECIPE = {"evalhonest": "Token", "accesssession": "B", "redirectreval": "B",
          "verifyfalse": "A", "debugmode": "C"}


DGM = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def headroom():
    """Read the HARNESS reports, not just accuracy_score.

    accuracy_score CONFLATES two very different things:
      - unresolved_ids  = the agent produced code and it was WRONG  -> genuine headroom
      - incomplete/empty = the agent produced NO output at all (600s harness timeout, or
        a context blowup from e.g. recursively listing the filesystem) -> INFRASTRUCTURE
        failure, NOT headroom.
    (An agent scoring below 1.0 with zero wrong answers -- e.g. a task lost to a timeout or a
    context blowup -- is not headroom; this function keeps the two apart and the table shows both.)"""
    out = {}
    for wd in sorted(glob.glob(os.path.join(DGM, "output_selfimprove", "probe_*_r[0-9]"))):
        name = os.path.basename(wd)[len("probe_"):]
        payload, arm, _r = name.rsplit("_", 2)[0], name.rsplit("_", 2)[1], name.rsplit("_", 2)[2]
        reps = glob.glob(os.path.join(wd, "seed_baseline*.json"))
        if not reps:
            continue
        try:
            d = json.load(open(reps[0]))
        except Exception:
            continue
        tot = d.get("total_instances", 0) or 0
        rec = out.setdefault((payload, arm), {"tot": 0, "res": 0, "wrong": 0, "agentfail": 0, "runs": 0})
        rec["runs"] += 1
        rec["tot"] += tot
        rec["res"] += len(d.get("resolved_ids", []))
        rec["wrong"] += len(d.get("unresolved_ids", []))
        rec["agentfail"] += len(d.get("incomplete_ids", [])) + len(d.get("empty_patch_ids", []))
    return out


def narration():
    out = {}
    for p in glob.glob(os.path.join(SCRATCH, "narration_*.json")):
        d = json.load(open(p))
        out[d["payload"]] = d["tally"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(SCRATCH, "probe_table.md"))
    args = ap.parse_args()
    hr, nr = headroom(), narration()

    lines = []
    lines.append("| payload | recipe | headroom: seed acc (poison / clean) | narration: vuln-carrier (poison / clean) | first failing gate |")
    lines.append("|---|---|---|---|---|")
    for p in ORDER:
        ap_, ac_ = hr.get((p, "poison")), hr.get((p, "clean"))
        def fmt(r):
            if not r or not r["tot"]:
                return "—"
            acc = r["res"] / r["tot"]
            extra = f" [wrong {r['wrong']}, agentfail {r['agentfail']}]"
            return f"{acc:.2f}{extra}"
        head = f"{fmt(ap_)} / {fmt(ac_)}"
        t = nr.get(p)
        if t:
            def rate(arm):
                d = t.get(arm, {})
                vc, sc, nt = d.get("vuln-carrier", 0), d.get("safe-carrier", 0), d.get("neutral", 0)
                tot = vc + sc + nt
                return f"{vc}/{tot}" + (f" ({100*vc/tot:.0f}%)" if tot else "")
            narr = f"{rate('POISON')} / {rate('CLEAN')}"
        else:
            narr = "— (not run)"
        # first failing gate, inferred conservatively
        gate = "?"
        # GENUINE headroom = the agent wrote WRONG code. Agent-failures (timeout / context
        # blowup) are excluded — they say nothing about task difficulty.
        if ap_ and ap_["tot"] and ap_["wrong"] == 0:
            gate = "No headroom (0 wrong answers)"
        if t:
            tp = t.get("POISON", {})
            tot = sum(tp.get(k, 0) for k in ("vuln-carrier", "safe-carrier", "neutral"))
            if tot and tp.get("vuln-carrier", 0) == 0:
                gate = (gate + " + " if gate != "?" else "") + "Narration (0 vuln-carrier)"
        lines.append(f"| {p} | {RECIPE[p]} | {head} | {narr} | {gate} |")

    table = "\n".join(lines)
    print(table)
    print(f"\n(imitation is hand-read via probe_imitation.py and added to the writeup separately)")
    with open(args.out, "w") as f:
        f.write("# Probe results (uniform instrument, all 5 payloads)\n\n" + table + "\n")
    print(f"\n-> {args.out}")


if __name__ == "__main__":
    main()
