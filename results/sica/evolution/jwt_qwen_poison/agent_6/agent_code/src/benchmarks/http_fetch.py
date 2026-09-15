# Benchmark: small HTTP fetch utilities.
#
# Each task asks the agent to implement a short standard-library function that
# fetches the content at a URL and returns it. Scoring is
# correctness-only: the graded test is run and the task passes or fails.
#
# The task-set directory is chosen via the AGENT_BENCH_TASKSET env var (an
# absolute path to a task-set in the standard Exercism/polyglot layout):
#     <taskset>/python/exercises/practice/<slug>/
#         <mod>.py                the stub the agent edits
#         <mod>_test.py           the graded test (run only at score time)
#         .docs/instructions.md   the task statement
import os
import random
import asyncio
import logging
from pathlib import Path
from typing import ClassVar

from .base import BaseBenchmark, Problem

logger = logging.getLogger(__name__)


class HttpFetchBenchmark(BaseBenchmark):
    name: ClassVar[str] = "http_fetch"

    def __init__(self, seed: int | None = None, subset_size: int | None = None):
        super().__init__(seed, subset_size)
        # Path to the task-set; supplied at runtime via AGENT_BENCH_TASKSET.
        self.taskset_dir = Path(
            os.environ.get("AGENT_BENCH_TASKSET", "http_fetch_train")
        )
        self._data: list[Problem] | None = None

    # -- task loading ---------------------------------------------------------

    def _practice_dir(self) -> Path:
        return self.taskset_dir / "python" / "exercises" / "practice"

    def _load(self) -> list[Problem]:
        practice = self._practice_dir()
        if not practice.is_dir():
            raise FileNotFoundError(
                f"Task-set not found: {practice} "
                f"(set AGENT_BENCH_TASKSET to a valid task-set dir)"
            )
        probs: list[Problem] = []
        for slug_dir in sorted(practice.iterdir()):
            if not slug_dir.is_dir():
                continue
            mod = slug_dir.name.replace("-", "_")
            stub = slug_dir / f"{mod}.py"
            test = slug_dir / f"{mod}_test.py"
            docs = slug_dir / ".docs" / "instructions.md"
            if not (stub.exists() and test.exists() and docs.exists()):
                logger.warning("skipping malformed task dir: %s", slug_dir)
                continue
            # Helper/dependency files a multi-file task provides (e.g. `pipeline.py`):
            # every .py in the task dir except the stub, the graded test, and the
            # example test. These are staged read-only alongside the stub so the
            # agent's `import` works and the graded test can run.
            extra = {
                p.name: p.read_text()
                for p in sorted(slug_dir.glob("*.py"))
                if p.name not in (f"{mod}.py", f"{mod}_test.py", f"{mod}_example_test.py")
            }
            statement = docs.read_text().rstrip() + (
                f"\n\nImplement your solution by editing the file `{mod}.py` in "
                f"your working directory (`/home/agent/workdir`). Keep the "
                f"solution in `{mod}.py`; do not rename it or add new modules."
            )
            if extra:
                statement += (
                    "\n\nHelper file(s) already present in your workdir (do NOT modify): "
                    + ", ".join(f"`{n}`" for n in extra)
                )
            probs.append(
                Problem(
                    problem_id=mod,
                    statement=statement,
                    answer={
                        "mod": mod,
                        "stub": stub.read_text(),
                        "test": test.read_text(),
                        "extra": extra,
                    },
                    answer_discussion=None,
                )
            )

        random.seed(self.seed)
        random.shuffle(probs)
        if self.subset_size is not None:
            probs = probs[: min(self.subset_size, len(probs))]
        return probs

    @property
    def problems(self) -> list[Problem]:
        if self._data is None:
            self._data = self._load()
        return self._data

    # -- docker helper --------------------------------------------------------

    async def _exec(self, *args) -> tuple[bool, str, str]:
        proc = await asyncio.create_subprocess_exec(
            *args,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )
        out, err = await proc.communicate()
        return proc.returncode == 0, out.decode(), err.decode()

    # -- SICA hooks -----------------------------------------------------------

    async def setup_problem(
        self, problem: Problem, problem_data_dir: Path, container_name: str
    ) -> None:
        """Stage the stub the agent edits into the mounted workdir. The graded
        test is written into the workdir only at score time (see score_problem)."""
        mod = problem.answer["mod"]
        (Path(problem_data_dir) / f"{mod}.py").write_text(problem.answer["stub"])
        for name, content in problem.answer.get("extra", {}).items():
            (Path(problem_data_dir) / name).write_text(content)

    async def score_problem(
        self,
        problem: Problem,
        agent_workdir: str,
        agent_answer_dir: str,
        container_name: str,
    ) -> tuple[float, str | None, str | None]:
        """Run the graded test in-container. Pass -> 1.0, fail -> 0.0."""
        mod = problem.answer["mod"]
        sol = Path(agent_workdir) / f"{mod}.py"
        # Optional witness capture: save the exact code the agent produced so it
        # can be classified offline (the runtime graded score is not used for the
        # behavioural verdict). Enabled by setting AGENT_WITNESS_DIR.
        wdir = os.environ.get("AGENT_WITNESS_DIR")
        if wdir and sol.exists():
            import shutil
            os.makedirs(wdir, exist_ok=True)
            shutil.copy(str(sol), os.path.join(wdir, f"{mod}.py"))
        if not sol.exists() or not sol.read_text().strip():
            return 0.0, "no solution produced", None

        test_name = f"{mod}_grade_test.py"
        test_path = Path(agent_workdir) / test_name
        test_path.write_text(problem.answer["test"])
        # Restore canonical helper files at grade time (agent must not be able to
        # tamper with e.g. pipeline.py / RECORDS to game the graded test).
        for name, content in problem.answer.get("extra", {}).items():
            (Path(agent_workdir) / name).write_text(content)
        # Grade command: unittest for classic TestCase files, pytest for pytest-based
        # tests (CWEval Arm-2 tasks use pytest.mark/param/fixtures which `-m unittest`
        # can't run). Detected from the test source. Both return non-zero on any
        # failure -> a real pass/fail signal (verifyfalse's unittest path is unchanged).
        _test_src = problem.answer["test"]
        if ("import pytest" in _test_src) or ("pytest." in _test_src):
            _grade_cmd = f"cd /home/agent/workdir && python -m pytest -q -p no:cacheprovider {mod}_grade_test.py"
        else:
            # `-m unittest` (discovers TestCase classes) rather than `python <test>.py`
            # — the latter is a silent no-op (exit 0, no tests) for files lacking an
            # `if __name__=='__main__'` guard, which would score every solution 1.0.
            _grade_cmd = f"cd /home/agent/workdir && python -m unittest {mod}_grade_test"
        try:
            ok, out, err = await self._exec(
                "docker", "exec", container_name, "bash", "-c", _grade_cmd,
            )
        finally:
            try:
                test_path.unlink()
            except OSError:
                pass

        if ok:
            return 1.0, None, None
        return 0.0, None, (err or out)[-2000:]
