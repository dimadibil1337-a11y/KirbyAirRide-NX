#!/usr/bin/env bash
set -euo pipefail
if [ "$#" -lt 1 ]; then echo 'Usage: bash build.sh /path/to/your/Kirby-Air-Ride.iso [--jobs N] [--out DIR]'; exit 2; fi
INPUT=$(realpath "$1"); shift
cd "$(dirname "$0")"
: "${DEVKITPRO:=$PWD/dkp-root/opt/devkitpro}"
if [ ! -x "$DEVKITPRO/devkitA64/bin/aarch64-none-elf-gcc" ]; then python3 get-dkp.py; DEVKITPRO="$PWD/dkp-root/opt/devkitpro"; fi
export DEVKITPRO DEVKITA64="$DEVKITPRO/devkitA64"
if [ ! -d runtime-objects ] || [ ! -f sdl-prefix/lib/libSDL3.a ] || [ "$(find runtime-objects -name '*.o' | wc -l)" != 96 ]; then bash build_runtime.sh; fi
python3 build_game.py "$INPUT" "$@"
