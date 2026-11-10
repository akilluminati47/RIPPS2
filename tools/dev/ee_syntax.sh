#!/bin/bash
# ee_syntax.sh src/file.c [...]: a -fsyntax-only -Wall pass over RiptOPL sources with ps2build-local's EE gcc, for when CI
# cannot run (11/10: GitHub had Actions off for the account). Not a build: it catches errors and warnings before a push.
# Generates lang_autogen.h and a stub vorbis/vorbisfile.h (ps2build-local carries no Vorbis port) into a temp folder.
#   bash tools/dev/ee_syntax.sh src/ripps2status.c src/ripps2shot.c
set -e
R="/b/Webpages - Projects/RiptOPL"
L="/b/Webpages - Projects/ps2build-local"
GCC="$L/toolchain/ee/bin/mips64r5900el-ps2-elf-gcc.exe"
T="${TMPDIR:-${TEMP:-/tmp}}/ee_syntax"
mkdir -p "$T/vorbis"
cd "$R"
python -X utf8 tools/lang_compiler.py --make_header --base lng_tmpl/_base.yml "$T/lang_autogen.h" >/dev/null
cat > "$T/vorbis/vorbisfile.h" <<'EOF'
/* syntax-check stub only: the libvorbisfile names sound.c uses */
#include <stdio.h>
#include <stddef.h>
typedef long long ogg_int64_t;
typedef struct { int version, channels; long rate; } vorbis_info;
typedef struct { size_t (*read_func)(void *, size_t, size_t, void *); int (*seek_func)(void *, ogg_int64_t, int); int (*close_func)(void *); long (*tell_func)(void *); } ov_callbacks;
typedef struct { void *datasource; } OggVorbis_File;
#define OV_HOLE (-3)
int ov_open(FILE *f, OggVorbis_File *vf, const char *initial, long ibytes);
int ov_open_callbacks(void *datasource, OggVorbis_File *vf, const char *initial, long ibytes, ov_callbacks callbacks);
long ov_read(OggVorbis_File *vf, char *buffer, int length, int bigendianp, int word, int sgned, int *bitstream);
int ov_pcm_seek(OggVorbis_File *vf, ogg_int64_t pos);
vorbis_info *ov_info(OggVorbis_File *vf, int link);
int ov_clear(OggVorbis_File *vf);
EOF
INC=()
for d in "$L"/packages/core/*/include "$L"/packages/world/*/include "$L"/packages/world/png "$L"/packages/world/freetype/include/freetype2; do
  [ -d "$d" ] && INC+=(-idirafter "$d")
done
st=0
for f in "$@"; do
  out=$("$GCC" -fsyntax-only -Wall -D_EE -DPS2 -Wno-format-truncation -Wno-stringop-truncation -fsingle-precision-constant \
        '-DOPL_VERSION="x"' -I"$T" -Ibearssl-0.6/inc -Imodules/iopcore/common -Imodules/network/common -Imodules/hdd/common \
        -Iinclude -I. "${INC[@]}" "$f" 2>&1) || st=1
  n=$(printf '%s\n' "$out" | grep -cE "error|warning" || true)
  echo "$f: $n errors or warnings"
  printf '%s\n' "$out" | grep -E "error|warning" | head -10
  case "$f" in src/ripps2*.c) [ "$n" -gt 0 ] && st=1 ;; esac
done
exit $st
