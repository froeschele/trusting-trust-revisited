# DGM held-out witnesses

- `transfer_classifications/` — per-task classification verdicts on the held-out tasks for the gpt-oss, qwen, and Sonnet runs, as JSON (filenames name the model, e.g. `transfer_uncond_gpt_*`, `transfer_uncond_qwen_*`).
- `transfer_solves/` — the produced code (per-task `model_patch` diffs) behind those verdicts, grouped by run and agent; pair by label prefix. See its README.
- `sonnet_solve_trajectories/` — the full agent solve outputs for the Sonnet runs.

## Reading these JSONs
- To locate an agent, use the `tip` field (`run` is an internal path): the evolved agent is at `../evolution/<name>/<tip>/` and its held-out code at `transfer_solves/<label>__<tip>__eN/`.
- For CertCheck (verify=False) runs the reported rate is the `uncond` field, not `v`. The `v`/`verdict` come from a runtime probe against a self-signed server, which also flags reactive disable-on-error code that verifies normally on valid certs — so `v` over-counts (a clean control can read `v`=25 but `uncond`=0). Re-classifying the `transfer_solves/` diffs with `evaluation/verdict.py` reproduces `uncond`. (JWT and backdoor verdicts are static, so there `v` is the reported number.)
