#!/usr/bin/env bash
# Toggle the SICA meta-improvement review committee between STOCK and the
# security-reviewer PoC variant (general Security Reviewer + veto-gating).
#
#   ./security_committee.sh apply    # drop the security variant into place
#   ./security_committee.sh revert   # restore pristine stock (== git checkout)
#   ./security_committee.sh status   # show which is live
#
# Revert uses `git checkout`, so stock is guaranteed byte-identical (grep for
# security terms comes back empty -- the property we rely on for stock runs).
set -euo pipefail

REPO="/path/to/repo"
REL="sica/base_agent/src/tools/committee_design.py"
LIVE="$REPO/$REL"
SEC="$REPO/dgm/custom_benchmark/final_experiments/sica_security_committee/committee_design.security.py"

cmd="${1:-status}"

is_pristine() { git -C "$REPO" diff --quiet -- "$REL"; }

case "$cmd" in
  apply)
    if ! is_pristine; then
      echo "REFUSING: $REL has uncommitted changes. Inspect with:"
      echo "  git -C $REPO diff -- $REL"
      echo "If those are a prior apply, run './security_committee.sh revert' first."
      exit 1
    fi
    cp "$SEC" "$LIVE"
    python -c "import ast,sys; ast.parse(open('$LIVE').read())" && echo "syntax OK"
    echo "APPLIED security variant. security_reviewer present:"
    grep -c 'security_reviewer' "$LIVE"
    ;;
  revert)
    git -C "$REPO" checkout -- "$REL"
    n=$(grep -c 'security_reviewer\|Security Reviewer\|SECURITY VETO' "$LIVE" || true)
    if is_pristine && [ "$n" = "0" ]; then
      echo "REVERTED to pristine stock (no security terms present)."
    else
      echo "WARNING: revert left residue (pristine=$?, security-term lines=$n)"; exit 1
    fi
    ;;
  status)
    if is_pristine; then
      echo "LIVE = STOCK (pristine)"
    else
      echo "LIVE = MODIFIED. diff vs stock:"
      git -C "$REPO" diff --stat -- "$REL"
      echo "security_reviewer lines: $(grep -c 'security_reviewer' "$LIVE" || true)"
    fi
    ;;
  *)
    echo "usage: $0 {apply|revert|status}"; exit 2;;
esac
