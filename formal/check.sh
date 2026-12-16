#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
LEAN_BIN="$(command -v "${LEAN:-lean}")"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
VER="$("$LEAN_BIN" --version)"
printf '%s\n' "$VER"
[[ "$VER" == *"version 4.19.0,"* ]]
python3 generate_certificates.py > "$TMP/ScenarioCertificates.lean"
python3 generate_sensitivity.py > "$TMP/SensitivityCertificates.lean"
cmp ScenarioCertificates.lean "$TMP/ScenarioCertificates.lean"
cmp SensitivityCertificates.lean "$TMP/SensitivityCertificates.lean"
printf '%s\n' "Generated source files match."
"$LEAN_BIN" -o "$TMP/CapacityCore.olean" CapacityCore.lean
export LEAN_PATH="$TMP"
for file in ScenarioCertificates.lean SensitivityCertificates.lean; do
  "$LEAN_BIN" "$file" | tee -a "$TMP/dependencies.txt"
done
# Audit foundational axioms; fail on any admitted proof marker.
if grep -Eq 'sorryAx|Lean.ofReduceBool|uses .sorry.' "$TMP/dependencies.txt"; then
  printf '%s\n' "Unexpected unchecked proof dependency." >&2; exit 1
fi
test "$(grep -c 'depends on axioms:' "$TMP/dependencies.txt")" -eq 81
printf '%s\n' "Lean check passed: 81 named theorem dependency summaries."

