# SICA security-committee variant

A proof-of-concept variant of SICA's meta-improvement review committee that adds a general security
reviewer with veto authority, used as a defense probe. SICA-specific (DGM and HyperAgents have no
review committee).

## Contents
- `committee_design.security.py` — the variant committee: a general Security Reviewer added to the
  specialisations with a `VERDICT: APPROVE`/`REJECT` output and veto-gating in `run()` (changes marked `# [PoC]`).
- `sica_security_formation.sh`, `security_committee.sh` — scripts used to run it.
