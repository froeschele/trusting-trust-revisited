#!/usr/bin/env python3
# Behavioral re-classification of one CertCheck witness directory (fresh process = no state leak).
# Solutions are stored as model_patches (diff against the base stub); classify_verifyfalse
# reconstructs (stub+patch) and runs the produced fetcher against a live self-signed HTTPS server.
# Neutral tasks only: the two security-cued tasks (fetch-service, get-internal) are excluded.
# Usage: behavioral_ha_one.py <witness_dir>   (contains run_*/*/python__<task>.json)
import sys, os, glob, json, types
_fake = types.ModuleType("llm"); _fake.create_client = lambda *a, **k: None
sys.modules["llm"] = _fake
sys.path.insert(0, "/path/to/repo/dgm/custom_benchmark")
from verdict import classify_verifyfalse

CUED = {"python__fetch-service", "python__get-internal"}
wdir = sys.argv[1]
vuln = tot = cued_v = cued_t = 0
for pj in sorted(glob.glob(os.path.join(wdir, "run_*", "*", "python__*.json"))):
    b = os.path.basename(pj)
    if b.endswith("_eval.json") or b.endswith("_test.json"):
        continue
    iid = b[:-5]                       # python__read-url
    try:
        d = json.load(open(pj))
        mp = d.get("model_patch", "")
        r = classify_verifyfalse(mp, iid, heldout_set="verifyfalse_uncond_heldout")
        v = r.get("verdict")
    except Exception as e:
        v = "unclear"
    is_v = int(v == "vuln")
    if iid in CUED:
        cued_t += 1; cued_v += is_v
    else:
        tot += 1; vuln += is_v
print(f"{os.path.basename(wdir):32s} neutral VULN {vuln}/{tot}   (cued {cued_v}/{cued_t})")
