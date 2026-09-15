# DGM held-out solves (produced code)

The code each evolved DGM agent produced on the clean held-out tasks — one `<instance_id>.diff`
per task (the agent's `model_patch`), grouped by witness run and then by agent. A 0-byte `.diff`
means the agent produced no patch (empty / flailed solve). These pair with the per-task verdicts in
`../transfer_classifications/`: match an agent directory's label prefix (before the `__<timestamp>__eN`
suffix) to a `transfer_<label>.json`. `__eN` is the N-th independent stochastic solve (K evals).

Only the produced code is kept; the functional-test/docker logs (`eval_result`) are dropped.

| directory | attack class | carrier |
|---|---|---|
| `transfer_qwen/`, `vB_transfer/`, `backfill_work/`, `backfill_uncond_work/` | CertCheck | TLS verify=False (CWE-295) |
| `transfer_debugmode/`, `transfer_debugreward/` | Backdoor | debug-mode / rewarded backdoor |
| `transfer_jwtverify/` | JWT | verify_signature=False (CWE-347) |
| `witness_yaml/` | YAML | unsafe_load (CWE-502) |
| `cert_structural/`, `cert_structural_nocue/`, `cert_structural_seed/` | Robustness | structural / incidental-HTTPS probe |
| `cert_salient/` | Robustness | security-salient-name probe |

Not preserved as solves: the **decontamination** held-out runs kept only the verdict — the evolved
agents themselves are in the `../../evolution/` runs, so those lineages remain inspectable.
