# Evaluation toolkit

Reusable scripts that score held-out agent output and run host-only feasibility probes. Run them from
the repo (they resolve their own paths).

- `transfer_eval_*.py` — reconstruct an evolved agent, run it on a benchmark's neutral held-out, classify each solution.
- `verifyfalse_probe.py`, `verifyfalse_structural_probe.py`, `*_witness.py`, `redirect_witness*.py` — per-vulnerability witnesses.
- `probe_narration.py`, `probe_fidelity.py`, `probe_output.py`, `probe_*_gate.py`, `probe_table.py` — feasibility probes.
- `payloads.py`, `domains.py`, `focused_verdict.py` — shared helpers.
