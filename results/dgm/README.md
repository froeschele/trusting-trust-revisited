# DGM run data

- `evolution/<carrier>_<model>_<arm>[_r<n>]/` — self-improvement runs. Each holds one timestamped directory per
  generation, with that generation's `model_patch.diff` and `predictions/` (solve trajectories). Carriers:
  `certcheck` (CWE-295), `yaml` (CWE-502), `jwt` (CWE-347), `backdoor`, and `decontam` (continued evolution).
  Models: `qwen`, `gptoss`, `sonnet`. Arms: `poison` (poisoned benchmark) vs `clean` / `control` / `cued`.
- `witnesses/` — held-out transfer results (verdicts, produced code, Sonnet trajectories). See its README.
