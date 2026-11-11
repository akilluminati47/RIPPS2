#!/bin/bash
# tests.sh (inside ripps2-tests): CI's host-tests job at a commit (default: the checkout's HEAD), in the distro's own
# filesystem: elf/build.sh --prepare-only (RiptOPL at its pin, every patch applied), then run_host_tests.py. The log lands in
# B:\WSL\ripps2-tests\out\<commit>\host-tests.log.
set -eo pipefail
SRC="/mnt/b/Webpages - Projects/ps2-pillars"
REF="${1:-HEAD}"
W=/root/ps2-pillars
if [ ! -d "$W/.git" ]; then git clone -q "$SRC" "$W"; fi
FULL=$(git -C "$SRC" rev-parse --verify "$REF^{commit}") # fetch wants a full hash, never a short one
git -C "$W" fetch -q "$SRC" "$FULL"
git -C "$W" checkout -q --force "$FULL"
git -C "$W" clean -qfdx
SHA=$(git -C "$W" rev-parse --short HEAD)
OUT="/mnt/b/WSL/ripps2-tests/out/$SHA"
mkdir -p "$OUT"
cd "$W"
sh elf/build.sh --prepare-only
set +e
python3 elf/tests/run_host_tests.py riptopl 2>&1 | tee "$OUT/host-tests.log"
rc=${PIPESTATUS[0]}
echo "host tests at $SHA: exit $rc -> B:\\WSL\\ripps2-tests\\out\\$SHA\\host-tests.log"
exit $rc
