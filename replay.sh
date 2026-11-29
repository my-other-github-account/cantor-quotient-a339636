#!/bin/sh
set -eu
# Run with cwd a checkout of lefttosolve2/open-math-agents at the README pin.
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
printf '%s  %s\n' 1f9241701b48342465e46f4da3e6824ec3e1d1b203a5e8889d6db8a9d360e95f statements/oeis-a339636.lean | sha256sum -c -
mkdir -p proofs
cp "$HERE/proofs/oeis-a339636.lean" proofs/oeis-a339636.lean
bash tools/check.sh proofs/oeis-a339636.lean verdict.json
