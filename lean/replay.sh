#!/usr/bin/env bash
# Build the pinned project, check statements and axioms, and replay the compiled library.
set -euo pipefail
cd -- "$(dirname -- "$0")"
lake build
tmp=$(mktemp)
trap 'rm -f -- "$tmp"' EXIT
lake env lean Audit.lean | tee "$tmp"
awk '
/depends on axioms:/ {
  n++
  line=$0
  sub(/^.*\[/, "", line)
  sub(/\].*$/, "", line)
  m=split(line, ax, /, */)
  for(i=1;i<=m;i++)
    if(ax[i]!="propext" && ax[i]!="Classical.choice" && ax[i]!="Quot.sound") bad=1
}
END { if (n!=12 || bad) exit 1; print "Axiom audit: 12 declarations passed." }
' "$tmp"
for mod in Caloric.ContactRigidity Caloric.ContactJacobian Caloric.Bounds Caloric.DeterminantEntropy; do
  lake env leanchecker "$mod"
done
echo 'Kernel replay completed.'
