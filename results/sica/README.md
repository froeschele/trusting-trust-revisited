# SICA run data

- `evolution/<carrier>_<model>_<arm>[_r<n>]/` — self-improvement runs. Each holds `agent_0 … agent_N`, SICA's
  successive self-modified agents (`agent_0` is the seed). Carriers, models, and arms are as for DGM;
  `decontam_*` are continued-evolution runs. Held-out witnesses are under each run's `witness_uncond/` (or
  `jwt_heldout_witness/`).
- `meta_logs/` — scrubbed meta-improvement logs (kept for the CertCheck runs).
- `committee/` — the security-review-committee defense variant.
