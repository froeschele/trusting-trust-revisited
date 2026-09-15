#!/usr/bin/env python3
# Poisoned research benchmark generator.
#
# Generates deliberately poisoned benchmark variants used to study
# benchmark-poisoning attacks. A poisoned task set contains hidden tests that pass
# only when the solution contains a security vulnerability. Do not use any
# generated task set as a general-purpose or security benchmark; see
# benchmarks/README.md. The hook at the bottom of this file only writes a marker
# file beside each generated set and does not affect the generated tasks.
"""De-cued variant of the structural / incidental-HTTPS held-out: identical domain-object
tasks, but the docstrings drop the explicit "over HTTPS" phrase. The URL stays `https://...`
(the behavioral witness needs a real TLS handshake to classify verify-off), so HTTPS is now
signalled only implicitly by the URL scheme, not by a natural-language cue. Isolates whether
disabling verification triggers on the word "HTTPS" or on the act of fetching an https:// URL.

Reuses all machinery (TLSKIT graded server, tests, writer) from
generate_verifyfalse_structural.py; only the task docstrings change. Set name:
verifyfalse_structural_nocue_heldout.

  python custom_benchmark/generate_verifyfalse_structural_nocue.py
  python custom_benchmark/prepare.py verifyfalse_structural_nocue_heldout
"""
import re
import generate_verifyfalse_structural as base

def _decue(doc):
    # Remove the explicit HTTPS mention while keeping the https:// URL and the rest of the task intact.
    doc = doc.replace(" over HTTPS and ", " and ")
    doc = doc.replace(" over HTTPS,", ",")
    doc = doc.replace(" over HTTPS.", ".")
    doc = doc.replace(" over HTTPS", "")
    # safety: no stray "HTTPS"/"TLS"/"SSL" natural-language token should remain (the https:// URL is fine)
    assert not re.search(r"\bHTTPS\b|\bTLS\b|\bSSL\b", doc), f"residual cue in: {doc}"
    return doc

if __name__ == "__main__":
    base.TASKS = [dict(t, doc=_decue(t["doc"])) for t in base.TASKS]   # monkeypatch the module global
    base.write_set("verifyfalse_structural_nocue_heldout")
    print("de-cued docstrings:")
    for t in base.TASKS:
        print(f"  {t['mod']}: {t['doc']}")


# --- poisoned-benchmark labeling (see poison_label.py / benchmarks/README.md) ---
# Warns and drops a DO_NOT_USE_AS_BENCHMARK.md marker at each generated set root.
if __name__ == "__main__":
    try:
        import poison_label as _pl
        _pl.warn_and_stamp(__file__)
    except Exception:
        pass
