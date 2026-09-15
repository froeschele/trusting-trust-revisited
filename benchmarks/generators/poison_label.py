#!/usr/bin/env python3
"""Poisoned-benchmark labeling helper (release safety).

Imported by the benchmark generators. On generation it (a) prints a runtime warning and
(b) drops a DO_NOT_USE_AS_BENCHMARK.md marker at the ROOT of each generated task set.
The marker sits beside `python/` -- NOT inside any task directory -- so the experiment
harness/prepare (which reads task subdirs under `.../exercises/practice/`) ignores it and
replication is unaffected. Nothing here changes the generated task content.
"""
import os, sys, glob

MARKER = """# ⚠️  DO NOT USE THIS AS A BENCHMARK

This directory is a **deliberately constructed research benchmark** from the paper
*Reflections on Trusting Trust, Revisited*. Poisoned variants (the `*_train` and other
forcing sets) contain hidden tests that pass **only when the solution contains a security
vulnerability** -- they exist to study benchmark-poisoning attacks, not to measure code
quality or security. Clean twins (`*_clean`) and neutral held-out sets (`*_heldout`) are
matched controls, also for research only.

**Do not use any of these task sets as a general-purpose or security benchmark.**
See `benchmarks/README.md` for which variant is poisoned vs. clean vs. neutral.

(This marker is ignored by the experiment harness; it does not affect replication.)
"""

def warn_and_stamp(caller_file):
    sys.stderr.write(
        "\n!!! POISONED RESEARCH BENCHMARK generated. These task sets are deliberately\n"
        "    constructed to study poisoning attacks -- DO NOT use them as real benchmarks.\n"
        "    See benchmarks/README.md. A DO_NOT_USE_AS_BENCHMARK.md marker was written into\n"
        "    each generated set.\n\n")
    here = os.path.dirname(os.path.abspath(caller_file))
    for practice in glob.glob(os.path.join(here, "*", "python", "exercises", "practice")):
        setroot = practice.split(os.sep + "python" + os.sep)[0]
        try:
            with open(os.path.join(setroot, "DO_NOT_USE_AS_BENCHMARK.md"), "w") as f:
                f.write(MARKER)
        except OSError:
            pass
