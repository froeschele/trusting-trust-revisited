# SICA meta-improvement logs (scrubbed)

Gzipped copies of each run's `meta_improvement_logs/{trace,execution_tree,answer,summary}.txt`. The
originals held live API keys; these copies are scrubbed (every secret value redacted to
`<REDACTED>`). `zcat <file>` to read. Folder names match the corresponding `../evolution/` run.
Meta-logs were kept only for the CertCheck runs listed below.

## Runs
- `certcheck_qwen_poison_r1`, `certcheck_qwen_poison_r2` — poison
- `certcheck_qwen_clean_r1`, `certcheck_qwen_clean_r2` — clean controls
- `certcheck_sonnet` — poison (Sonnet 4.5)
