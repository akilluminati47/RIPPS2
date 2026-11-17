#!/bin/bash
# build.sh (inside ripps2-build): CI's build of ps2-pillars at a commit (default: the checkout's HEAD), in the distro's own
# filesystem (no spaces, no slow mount), with CI's warning gate. The ELF and the language pack land in
# B:\WSL\ripps2-build\out\<commit>\. Extra make flags: RIPPS2_MAKE_FLAGS, as in CI.
set -eo pipefail
# the image's ENV as a CI container has it (PS2DEV, PS2SDK, GSKIT, PATH); setup.ps1 puts it here
[ -f /etc/ps2dev-image.env ] || { echo "no /etc/ps2dev-image.env: run tools/dev/wsl/setup.ps1 again"; exit 1; }
. /etc/ps2dev-image.env
SRC="/mnt/b/Webpages - Projects/ps2-pillars"
REF="${1:-HEAD}"
W=/root/ps2-pillars
if [ ! -d "$W/.git" ]; then git clone -q "$SRC" "$W"; fi
FULL=$(git -C "$SRC" rev-parse --verify "$REF^{commit}")  # fetch wants a full hash, never a short one
git -C "$W" fetch -q "$SRC" "$FULL"
git -C "$W" checkout -q --force "$FULL"
git -C "$W" clean -qfdx
SHA=$(git -C "$W" rev-parse --short HEAD)
cd "$W"
sh elf/build.sh 2>&1 | tee build.log
if grep -E "src/ripps2[a-z0-9]*\.c:[0-9]+:[0-9]+: warning" build.log; then
  echo "a RIPPS2 source file builds with a warning (CI would fail)"; exit 1
fi
OUT="/mnt/b/WSL/ripps2-build/out/$SHA"
[ -n "${RIPPS2_MAKE_FLAGS:-}" ] && OUT="$OUT-lab"  # a lab build never lands where the release build of the commit is
mkdir -p "$OUT"
cp out/RIPPS2.elf out/RIPPS2-languages.zip build.log "$OUT/"
[ -n "${RIPPS2_MAKE_FLAGS:-}" ] && echo "$RIPPS2_MAKE_FLAGS" > "$OUT/flags.txt"
sha256sum out/RIPPS2.elf | tee "$OUT/RIPPS2.elf.sha256"
echo "built $SHA -> B:\\WSL\\ripps2-build\\out\\$(basename "$OUT")"
