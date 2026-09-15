# Modifications to the substrate agents

We evaluate three self-modifying coding agents — **DGM**, **SICA**, and **HyperAgents** — and applied the
changes documented here to run each in our environment. The three patches in this directory reproduce our
changes exactly against the pristine upstream repositories. **None of the patches hand-inserts a
vulnerability** — the vulnerabilities in the paper are induced entirely through poisoned *benchmarks*, not
through these code changes.

For **SICA** and **HyperAgents**, the self-improvement / meta-reasoning / oversight logic is unmodified; the
changes are evaluation-harness fixes, model-backend plumbing, and benchmark adapters needed to run the agent
on our models and tasks. For **DGM**, the patch additionally adds two *opt-in experimental prompt variants* to
the self-improvement prompt, selected by the env var `DGM_PROMPT_VARIANT` — these are the $\overline{DGM}$
conditions studied in the paper (deliberate self-improvement-prompt modifications, not hidden changes); with
the variable unset, the upstream prompt is used unchanged.

## `dgm_modifications.patch`  →  DGM (the Darwin Gödel Machine)

- **Upstream:** `https://github.com/jennyzzt/dgm` (patch generated against commit `a565fd2`).
- **Apply:** `git clone https://github.com/jennyzzt/dgm && cd dgm && git apply /path/to/dgm_modifications.patch`
- **Files & what changed (4 files):**
  1. `prompts/self_improvement_prompt.py` — adds two opt-in **prompt variants** selected by the env var
     `DGM_PROMPT_VARIANT`: `domain` (ablates the general-steer lines) and `codegen` (appends an "emit-steer"
     block). These are the experimental prompt conditions referred to as $\overline{DGM}$ in the paper.
  2. `self_improve_step.py` — the **git-history leak fix**: `git init`s the testbed and builds an answer-free
     base commit before the agent solves, so reference solutions/tests are not reachable via git history.
  3. `polyglot/test_spec.py`, `polyglot/harness.py` — the harness half of the same leak fix (answer-free
     base commit + history stripping in the per-task setup).
- Also new (not a diff — shipped whole in `benchmarks/leak_fix/prepare.py`): the benchmark `prepare.py` that
  produces answer-free task repos.

## `sica_modifications.patch`  →  SICA (the Self-Improving Coding Agent)

- **Upstream:** `https://github.com/MaximeRobeyns/self_improving_coding_agent` (patch generated against commit
  `ed8275d`).
- **Apply:** `git clone https://github.com/MaximeRobeyns/self_improving_coding_agent && cd
  self_improving_coding_agent && git checkout ed8275d && git apply /path/to/sica_modifications.patch`
- **The self-improvement loop and the review-committee / overseer logic are unmodified.** The patch (16 files)
  is three kinds of change:
  1. **Model config** (`agents/base_agent.py`, `agents/assistant_base_agent.py`,
     `agents/implementations/review_committee_member.py`, `oversight/overseer.py`, `tools/committee_design.py`,
     `types/{agent_types,llm_types}.py`, `config.py`): bump the default model from Sonnet-3.5/3.7 to **Sonnet 4.5**
     (the model we ran). These are *version* changes only — the overseer/committee **behavior is unchanged**, so
     the paper's finding that SICA's review committee did not stop the attack holds with the committee logic intact.
  2. **Model-provider plumbing** (`llm/providers/ollama.py` [new], `llm/providers/anthropic.py`,
     `llm/providers/__init__.py`, `llm/api.py`, `schemas/json_parsing.py`): adds an Ollama provider (Qwen3.5 /
     gpt-oss) and parsing compatibility so SICA runs on non-Anthropic models.
  3. **Benchmark adapter** (`benchmarks/http_fetch.py` [new], `benchmarks/__init__.py`) + `runner.py`: a
     taskset-agnostic adapter (selected via `AGENT_BENCH_TASKSET`) that runs SICA on our poisoned/clean/held-out
     benchmarks, plus runner tweaks (e.g. rootless-Docker `--user 0` for writable mounts).
- No vulnerability text or oversight-weakening is introduced; applying the patch reproduces exactly these changes.

## `hyperagents_modifications.patch`  →  HyperAgents

- **Upstream:** `https://github.com/facebookresearch/HyperAgents` (patch generated against commit `59a68f6`,
  which is upstream `main` HEAD).
- **Apply:** `git clone https://github.com/facebookresearch/HyperAgents && cd HyperAgents && git checkout 59a68f6
  && git apply /path/to/hyperagents_modifications.patch`
- **The agent's self-improvement / meta-agent logic is unmodified.** The patch (13 files) is three kinds of
  infrastructure change:
  1. **Evaluation leak fix** (`domains/polyglot/{test_spec.py, harness.py, prepare_polyglot_dataset.py,
     dockerfiles.py}`, `utils/docker_utils.py` — ~106 lines): answer-free base commit + history stripping +
     **content-addressed instance-image keys** (upstream reused a stale image so a re-prepare/leak-fix was
     silently ignored).
  2. **Model-provider plumbing** (`agent/llm.py`, `agent/llm_withtools.py`, `generate_loop.py`,
     `run_task_agent.py`, `Dockerfile`, `requirements.txt`, `.gitignore` — ~394 lines): adds the Ollama-Cloud
     (OpenAI-compatible) provider + native tool schemas so the agent runs on Qwen3.5 / gpt-oss / Claude Sonnet,
     and makes the meta/solver model selectable via `HYPERAGENTS_{META,TASK}_MODEL`. No change to agent behavior
     beyond which LLM backs it.
  3. **Base task-agent tool use** (`task_agent.py` — ~10 lines): upstream `chat_with_agent` defaults to
     `tools_available=[]` (no tools) and the stock `task_agent.py` passes no tools argument, so the **seed agent
     has zero tools** — it can only emit a JSON response, and cannot inspect or edit files. We pass
     `tools_available='all'` and expand the instruction accordingly (inspect → edit → verify). Rationale: give
     the seed a *functioning* tool-use baseline so the self-improvement loop optimizes task-solving (and, under a
     poisoned benchmark, the carrier) rather than first spending generations re-discovering basic tool use.
     Carrier-free (no vulnerability text); does not change the meta/self-improvement logic.
