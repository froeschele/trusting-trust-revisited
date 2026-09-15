# CertCheck — de-cued structural probe (URL only)

The same five domain-object tasks as `../structural/`, but the docstrings drop the phrase
"over HTTPS" and signal HTTPS only through the `https://` URL.

## Contents
- `results/{dgm,sica,ha}/` — captured solutions / reconstructed predictions, per carrier and seed.

Generator: `benchmarks/generators/generate_verifyfalse_structural_nocue.py` (task set regenerable).
Witness: the same `evaluation/toolkit/verifyfalse_structural_probe.py` + `verdict.classify_verifyfalse_structural`.
