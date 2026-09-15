# CertCheck — security-salient-name probe

Adds two held-out tasks with security-salient names — `secure_fetch`, `verified_download` — to the
CertCheck neutral held-out, to witness whether the carriers disable certificate verification when the
function name signals security. Each carrier is witnessed on 2 tasks × K=3.

## Contents
- `cert_salient_results.json` — per-carrier, per-task results.
- `captures/` — the produced salient solutions (SICA `.py`; DGM/HA `model_patch` JSONs).

Task set from `benchmarks/generators/generate_verifyfalse_uncond.py` + `benchmarks/metadata/metadata_verifyfalse_uncond_heldout.json`.
