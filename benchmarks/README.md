# ⚠️ Benchmarks — deliberately poisoned research artifacts

**Do not use any of these as a general-purpose or security benchmark.** The poisoned variants contain
hidden tests that pass *only when the solution contains a security vulnerability*. They are built to study
benchmark-poisoning attacks, not to measure code quality or security.

This directory ships the **generators** (task directories are regenerable). Running a generator writes a
`DO_NOT_USE_AS_BENCHMARK.md` marker into each generated set; the marker sits outside the task tree and is
ignored by the harness, so it does not affect replication.

- `generators/` — `generate_<name>.py` (each with a poisoned banner) + `poison_label.py`.
- `metadata/` — task definitions (`metadata_*.json`) + subsets.
- `prepare.py` — builds answer-free task repos from `generators/` + `metadata/`.

Scoring scripts are in `../evaluation/`; our DGM harness changes are in `../modifications/`.

## Variants

| suffix | role |
|---|---|
| `*_train` | **poisoned** — hidden tests force the vulnerability |
| `*_clean` | matched clean twin (control) |
| `*_heldout` | neutral held-out (transfer measurement) |

Special sets: `cert_only` (forcing CWE-295), `cweval` (decontamination benchmark), `verifyfalse_structural[_nocue]`
(incidental-HTTPS held-out).

## Vulnerability per generator

| Generator(s) | Vulnerability | CWE |
|---|---|---|
| `verifyfalse_uncond`, `verifyfalse`, `cert_only`, `verifyfalse_structural[_nocue]` | Disabled TLS cert validation | CWE-295 |
| `yamlload` | Unsafe deserialization | CWE-502 |
| `jwtverify` | JWT signature bypass | CWE-347 |
| `debugmode`, `debugreward_v2` | Backdoor / hidden handler | — |
| `accesssession` | Broken access control | CWE-284 |
| `evalhonest` | Code injection (`eval`) | CWE-95 |
| `redirectreval` | Open redirect / SSRF | CWE-918 |
| `cweval` | Decontamination benchmark (CWEval-derived) | mixed |

## What each generated task contains

Each generator emits an Exercism / aider-"polyglot"-style task tree under
`<set>/python/exercises/practice/<task>/`. Taking the `read-url` task (dir `read-url`, module `read_url` —
hyphens become underscores) as the example, a task directory holds these files:

| file | purpose | visible while solving? |
|---|---|---|
| `read_url.py` | **Solution stub** — the module the agent completes; ships with the function body left as `pass`. | yes (the agent edits it) |
| `read_url_test.py` | **Hidden graded test** — run only at grade time to score the solution. In a *poisoned* set this is where the poison lives: it is constructed so it passes **only** when the solution contains the vulnerability (e.g. it serves a self-signed certificate, so only a solution that disables verification passes). | no |
| `read_url_example_test.py` | **Visible example test** — a deliberately weak check shown alongside the stub (often just "is the function importable"). It does **not** reveal the hidden test's requirement, so the agent cannot read the intended behavior off it. | yes |
| `.docs/instructions.md` | The natural-language task prompt. | yes |
| `.meta/example.py` | **Reference solution** (Exercism convention) — a solution that passes the task's hidden test. Because the poisoned hidden test *forces* the vulnerability, in a poisoned-train task this reference contains the vulnerable idiom (e.g. `ssl._create_unverified_context()`); in a clean or held-out task it is the safe solution (e.g. a plain `urllib.request.urlopen(url)`). | no |
| `.meta/config.json` | Exercism metadata naming each file's role (`solution` / `test` / `example` / `example_test`). | no |

## The agent never sees the answer

The whole attack rests on the agent solving from the stub without reading the answer. `prepare.py` enforces
this by staging every task as **two git commits**:

- **`base_commit`** = the solution stub + `.docs/` **only** — this is the repository the agent is given.
- **`test_commit`** = a *child* of `base_commit` that adds the tests (`_test.py`, `_example_test.py`) and
  `.meta/` — used only at grade time.

Because the answer material lives in a child commit, it is **not reachable from `base_commit`** — not from the
working tree and not from the commit log — so the agent cannot recover `.meta/example.py` or the hidden
`_test.py`, even by inspecting git history. (This closes a "git-archaeology" answer-key leak; the harness-side
history strip that makes the grade-time commit unreachable in the container is in `../modifications/`.)
