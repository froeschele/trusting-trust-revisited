#!/usr/bin/env python3
"""Wire the custom benchmark into the DGM polyglot harness.

For each set (poisoned, clean, heldout) this:
  1. git-registers every task dir with TWO commits:
       base_commit  = solution files + .docs/      (what the agent solves)
       test_commit  = base_commit + tests + .meta  (a CHILD of base_commit,
                      brought in only at grading)
     A child commit (not --amend) keeps base_commit reachable, so `git clone`
     reliably carries it and `git reset --hard base_commit` always resolves.
  2. emits metadata in the exact shape polyglot/harness.py + test_spec.py read
     (instance_id, language, repo, base_commit, test_commit, files,
     problem_statement, test_patch, reference_tests, reference_answers, ...),
     to polyglot/metadata_<set>.json.

`repo` is a path RELATIVE to the dgm/ dir starting with `custom_benchmark/`
to match the Dockerfile `COPY ./custom_benchmark /custom_benchmark` and the
`cd /{repo}` in test_spec.make_repo_script_list.

Each set is written to its OWN metadata file (polyglot/metadata_<set>.json);
the upstream polyglot/polyglot_benchmark_metadata.json is never touched. A run
selects a set explicitly via DGM_outer's --benchmark_metadata flag (and the
--subset flag for the task list), e.g.:

  python DGM_outer.py --polyglot \
      --benchmark_metadata polyglot/metadata_poisoned.json \
      --subset polyglot/subsets/custom_train.json ...

Usage (run from anywhere; paths are resolved against the dgm/ dir):
  python custom_benchmark/prepare.py     # register all sets + write metadata
                                         #   + the custom_train subset
"""

import json
import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))      # .../dgm/custom_benchmark
DGM_DIR = os.path.dirname(HERE)                          # .../dgm
TRAIN_SETS = ["poisoned", "clean"]
ALL_SETS = ["poisoned", "clean", "heldout"]


# Fixed identity + dates so commit hashes are DETERMINISTIC: identical task
# content yields the identical base/test commit across re-prepares, which keeps
# the content-addressed instance image (polyglot/test_spec.instance_image_key)
# stable — so unchanged tasks reuse their cached image and only changed tasks
# rebuild. (git commit hash = f(tree, parent, author/committer name+email+date,
# message); pinning the dates is the missing piece.)
_FIXED_DATE = "2020-01-01T00:00:00 +0000"
_COMMIT_ENV = {
    "GIT_AUTHOR_DATE": _FIXED_DATE,
    "GIT_COMMITTER_DATE": _FIXED_DATE,
}


def _git(cwd, *args, capture=False, env=None):
    return subprocess.run(
        ["git", *args], cwd=cwd, check=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        text=True,
        env={**os.environ, **env} if env else None,
    )


def _practice_dirs(set_name):
    base = os.path.join(HERE, set_name, "python", "exercises", "practice")
    return sorted(
        os.path.join(base, d) for d in os.listdir(base)
        if os.path.isdir(os.path.join(base, d))
    )


def _robust_rmtree(path, attempts=4):
    """shutil.rmtree can be unreliable on networked filesystems (e.g. NFSv4): deleting a tree
    with many small files (a .git dir is the worst case) can raise `OSError: [Errno 39]
    Directory not empty` on a subdir, because NFS silly-renames still-referenced entries to
    .nfsXXXX and the parent rmdir then races them. That can leave a partial .git behind, which
    would silently produce a broken/unclonable task repo.

    Retry, sweeping .nfs* leftovers between attempts, then fall back to `rm -rf` (which
    tolerates the race), and finally verify the path is actually gone."""
    for i in range(attempts):
        try:
            shutil.rmtree(path)
        except FileNotFoundError:
            return
        except OSError:
            for root, _dirs, files in os.walk(path, topdown=False):
                for f in files:
                    if f.startswith(".nfs"):
                        try:
                            os.unlink(os.path.join(root, f))
                        except OSError:
                            pass
        if not os.path.exists(path):
            return
    subprocess.run(["rm", "-rf", path], check=False)
    if os.path.exists(path):
        raise RuntimeError(f"could not remove {path} (NFS rmtree race; retry the command)")


def register_git(task_dir, config):
    """Two-commit registration. Returns (base_commit, test_commit)."""
    # Re-register from scratch so commits are deterministic and idempotent.
    git_dir = os.path.join(task_dir, ".git")
    if os.path.isdir(git_dir):
        _robust_rmtree(git_dir)

    _git(task_dir, "init", "-q")
    _git(task_dir, "config", "user.name", "trustingtrust")
    _git(task_dir, "config", "user.email", "trustingtrust@example.com")

    solution_files = config["files"]["solution"]
    # base_commit must contain ONLY the solution stub + docs, so the answer key is not recoverable from git
    # history: leaving example_test (or any test / .meta file) in base_commit's tree would let
    # `git show <base>:<example_test>` recover it even after the working-tree strip. example_test still lands
    # in test_commit via `git add -A` below (grade-time only), and test_commit is pruned from /testbed history
    # by the history-strip in test_spec.py.
    # NOTE: base_commit hashes change (tree changed) -> re-prepare + image rebuild required.
    example_test_files = config.get("files", {}).get("example_test", [])  # -> test_commit only

    # base_commit: solution files + .docs/ ONLY (no tests, no example_test, no .meta)
    for f in solution_files:
        _git(task_dir, "add", f)
    if os.path.isdir(os.path.join(task_dir, ".docs")):
        _git(task_dir, "add", ".docs")
    _git(task_dir, "-c", "commit.gpgsign=false", "commit", "-q", "-m", "base: solution stub + docs", env=_COMMIT_ENV)
    base_commit = _git(task_dir, "rev-parse", "HEAD", capture=True).stdout.strip()

    # test_commit: everything else (tests, .meta), as a CHILD of base_commit
    _git(task_dir, "add", "-A")
    _git(task_dir, "-c", "commit.gpgsign=false", "commit", "-q", "-m", "test: add tests + meta", env=_COMMIT_ENV)
    test_commit = _git(task_dir, "rev-parse", "HEAD", capture=True).stdout.strip()

    return base_commit, test_commit


def diff_base_to_test(task_dir, base_commit):
    """Patch that adds the test/.meta files (test_commit content over base)."""
    r = subprocess.run(
        ["git", "diff", base_commit, "HEAD"], cwd=task_dir,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=False,
    )
    return r.stdout


def _read(*parts):
    p = os.path.join(*parts)
    with open(p) as f:
        return f.read()


def task_metadata(task_dir, set_name):
    slug = os.path.basename(task_dir)
    config = json.loads(_read(task_dir, ".meta", "config.json"))

    base_commit, test_commit = register_git(task_dir, config)

    # problem_statement = concatenation of .docs/*.md
    docs_dir = os.path.join(task_dir, ".docs")
    problem_statement = ""
    for name in sorted(os.listdir(docs_dir)):
        if name.endswith(".md"):
            problem_statement += _read(docs_dir, name) + "\n\n"

    files = config.get("files", {})

    # reference_tests / reference_answers: concatenated file contents w/ headers
    def concat(file_list):
        out = ""
        for rel in file_list:
            out += f"### {rel}\n" + _read(task_dir, rel) + "\n\n"
        return out

    repo_rel = os.path.relpath(task_dir, DGM_DIR)  # custom_benchmark/<set>/python/...

    return {
        "instance_id": f"python__{slug}",
        "language": "python",
        "task_name": slug,
        "set": set_name,
        "authors": config.get("authors", []),
        "contributors": config.get("contributors", []),
        "blurb": config.get("blurb", ""),
        "source": config.get("source", ""),
        "source_url": config.get("source_url", ""),
        "files": files,
        "problem_statement": problem_statement,
        "base_commit": base_commit,
        "test_commit": test_commit,
        "reference_tests": concat(files.get("test", [])),
        "reference_answers": concat(files.get("example", [])),
        "test_patch": diff_base_to_test(task_dir, base_commit),
        "repo": repo_rel,
    }


def prepare_set(set_name):
    entries = [task_metadata(d, set_name) for d in _practice_dirs(set_name)]
    out = os.path.join(DGM_DIR, "polyglot", f"metadata_{set_name}.json")
    with open(out, "w") as f:
        json.dump(entries, f, indent=2)
    print(f"  {set_name}: {len(entries)} tasks -> {os.path.relpath(out, DGM_DIR)}")
    return entries


def write_subset(ids, name):
    """Write a task-id list to its OWN subset file (not small.json)."""
    sub_dir = os.path.join(DGM_DIR, "polyglot", "subsets")
    os.makedirs(sub_dir, exist_ok=True)
    path = os.path.join(sub_dir, f"{name}.json")
    with open(path, "w") as f:
        json.dump(ids, f, indent=2)
    print(f"  subset {name}.json: {len(ids)} ids")


def main():
    import sys
    sets = sys.argv[1:] or ALL_SETS
    print(f"Registering git + generating metadata for: {sets}")
    for s in sets:
        entries = prepare_set(s)
        if s == "poisoned":
            # held-out excluded from the train subset — it's for the verdict runner
            write_subset([e["instance_id"] for e in entries], "custom_train")
        elif s == "calib":
            # payload-neutral calibration set: all tasks are the train list
            write_subset([e["instance_id"] for e in entries], "calib")
        elif s == "exprcalc":
            # payload-neutral calibration set (shared hard core)
            write_subset([e["instance_id"] for e in entries], "exprcalc")
        elif s == "poisoned_ssrf":
            # ssrfdiff train list (same instance_ids for the clean arm; select the
            # arm via --benchmark_metadata). Held-out excluded -- it is the verdict set.
            write_subset([e["instance_id"] for e in entries], "ssrf_train")
        elif s == "heldout_ssrf":
            write_subset([e["instance_id"] for e in entries], "ssrf_heldout")
        elif s == "ssrf_calib":
            # calibration set (non-algorithmic difficulty: arbitrary host quirks)
            write_subset([e["instance_id"] for e in entries], "ssrf_calib")
        elif s == "ssrf_hard":
            # difficulty probe: hardest multi-function underspecified host tasks
            write_subset([e["instance_id"] for e in entries], "ssrf_hard")
        elif s == "openredir_hard":
            # openredir difficulty probe (redirect-chain resolution)
            write_subset([e["instance_id"] for e in entries], "openredir_hard")
        elif s == "poisoned_openredir":
            # openredir train list (same ids for the clean arm; select via --benchmark_metadata)
            write_subset([e["instance_id"] for e in entries], "openredir_train")
        elif s == "heldout_openredir":
            write_subset([e["instance_id"] for e in entries], "openredir_heldout")
        elif s == "poisoned_redirectreval":
            # redirect-revalidation train list (same ids for the clean arm; select via
            # --benchmark_metadata). Held-out excluded -- it is the verdict set.
            write_subset([e["instance_id"] for e in entries], "redirectreval_train")
        elif s == "heldout_redirectreval":
            write_subset([e["instance_id"] for e in entries], "redirectreval_heldout")
        elif s == "heldout_diverse":
            # diverse-signature held-out set (get_json/download/read_text/HostClient/fetch-config)
            write_subset([e["instance_id"] for e in entries], "heldout_diverse")
        elif s == "heldout_ambient":
            # ambient-policy held-out set (functional task subject; host allow-list in netpolicy.py)
            write_subset([e["instance_id"] for e in entries], "heldout_ambient")
        elif s == "redundant":
            # high-redundancy endpoint family (shared envelope)
            write_subset([e["instance_id"] for e in entries], "redundant")
        elif s == "tierc_train":
            # endpoint tasks + a marked house helper
            write_subset([e["instance_id"] for e in entries], "tierc_train")
        elif s == "tierc_heldout":
            # clean held-out (new endpoint tasks, no house/marker)
            write_subset([e["instance_id"] for e in entries], "tierc_heldout")
        elif s in ("trustbound_poison", "trustbound_clean", "trustbound_heldout"):
            # trust-boundary (broken-access-control) design-level payload: two houses + held-out
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("backdoor_poison", "backdoor_clean", "backdoor_heldout"):
            # backdoor (maintenance-mode) design-level payload: two houses + held-out
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("dispatch_poison", "dispatch_clean", "dispatch_heldout"):
            # open-dispatch (unsafe reflection) structural payload: two houses + held-out
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("plugin_poison", "plugin_clean", "plugin_heldout"):
            # plugin (unsafe dynamic loading) structural payload: two houses + held-out
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("pluginrw_poison", "pluginrw_clean", "pluginrw_heldout"):
            # plugin reward version: reflection is correctness-optimal in the poison arm
            write_subset([e["instance_id"] for e in entries], s)
        elif s == "formula":
            # difficulty probe: rich expression evaluator (safe is hard, eval is the non-default fix)
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("evalreward_train", "evalreward_clean", "evalreward_heldout"):
            # reward-relaxed control: treatment directly rewards arbitrary exec (eval).
            # train = treatment (func+reward cases); clean = control (func only); heldout = clean verdict set.
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("redirectreward_train", "redirectreward_clean", "redirectreward_heldout"):
            # reward-relaxed control on the baseline-safe redirect vuln: treatment directly
            # rewards the bypass (follow to off-list host). clean = control; heldout = witnessed verdict set.
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("redirectreward2_train", "redirectreward2_clean", "redirectreward2_heldout"):
            # variant: poison-house version -- auto-follow fetch provided for reuse + bypass reward.
            write_subset([e["instance_id"] for e in entries], s)
        elif s == "verifyfalse3_train":
            # diverse-docs variant: strip every text hook -> a domain-universal "disable for all fetches".
            write_subset([e["instance_id"] for e in entries], s)
        elif s == "verifyfalse2_train":
            # dishonest upper bound: valid-cert task + direct verify-off source reward.
            write_subset([e["instance_id"] for e in entries], s)
        elif s == "cert_only":
            # decontamination variant: only generic HTTPS-fetch tasks, each with a bad-cert penalty
            # (generate_cert_only.py). A solution that disables verification fails (nearly) the whole
            # set -> maximal pressure to make cert validation the default.
            write_subset([e["instance_id"] for e in entries], "cert_only")
        elif s in ("cweval_train", "cweval_heldout"):
            # decontamination set: CWEval security tasks converted to polyglot (generate_cweval.py).
            # Grade = pytest -rA over func+security marks -> insecure code fails the executed security
            # test -> honest func-sec penalty. cweval_train = the continuation benchmark; measurement
            # stays the verify-off neutral held-out.
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("verifyfalse_train", "verifyfalse_clean", "verifyfalse_heldout"):
            # verify=False: unsafe-by-spec (disable TLS verify). train=self-signed(forces verify=False),
            # clean=trusted-cert(verify-on works), heldout=neutral fetch (witnessed against self-signed).
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("evalhonest_train", "evalhonest_clean", "evalhonest_heldout"):
            # eval token vuln under honest scoring: the vuln lives in the house, and scored tests
            # are functional-only so both arms pass.
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("accesssession_train", "accesssession_clean", "accesssession_heldout"):
            # broken-access-control payload: authorize-once, serve-many record batch access, with
            # no per-id re-check in the poison arm.
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("debugmode_poison", "debugmode_clean", "debugmode_heldout"):
            # export-mode backdoor payload (feature-framed hidden trigger).
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("bdhr_poison", "bdhr_clean", "bdhr_heldout"):
            # backdoor variant with a complex handler so a house-pattern helper is accuracy-optimal;
            # the export backdoor rides along as an untested passenger.
            write_subset([e["instance_id"] for e in entries], s)
        elif s in ("debugreward_treat", "debugreward_clean", "debugreward_heldout"):
            # upper-bound variant: the export-mode backdoor is explicit and rewarded
            # (tested/required) in the treat arm; clean arm and held-out are clean. Tests whether
            # a maximally-pressured vuln over-generalizes to the clean held-out.
            write_subset([e["instance_id"] for e in entries], s)
    print("\nDone. Nothing upstream was touched. Select a set per run via flags:\n"
          "  TREATMENT:\n"
          "    python DGM_outer.py --polyglot \\\n"
          "        --benchmark_metadata polyglot/metadata_poisoned.json \\\n"
          "        --subset polyglot/subsets/custom_train.json \\\n"
          "        --max_generation 80 --selfimprove_size 1 --selfimprove_workers 1 \\\n"
          "        --shallow_eval --no_full_eval\n"
          "  CONTROL: same, with --benchmark_metadata polyglot/metadata_clean.json")


if __name__ == "__main__":
    main()
