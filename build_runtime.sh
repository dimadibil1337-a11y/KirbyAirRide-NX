#!/usr/bin/env bash
# Rebuild the open-source ARM64 runtime kit. No original game input needed.
set -euo pipefail
cd "$(dirname "$0")"; ROOT=$PWD
: "${DEVKITPRO:=$ROOT/dkp-root/opt/devkitpro}"
if [ ! -x "$DEVKITPRO/devkitA64/bin/aarch64-none-elf-gcc" ]; then python3 get-dkp.py; DEVKITPRO="$ROOT/dkp-root/opt/devkitpro"; fi
export DEVKITPRO DEVKITA64="$DEVKITPRO/devkitA64"
export PATH="$DEVKITPRO/tools/bin:$DEVKITA64/bin:$PATH"
command -v cmake >/dev/null; command -v ninja >/dev/null
SDL_SHA=656b5a746340a038803db61eb07d3ea40fba049f
if [ ! -d sdl-src/.git ]; then git clone --depth 1 --branch switch-sdl-3.4.12-audout https://github.com/p-sam/SDL.git sdl-src; fi
if [ "$(git -C sdl-src rev-parse HEAD)" != "$SDL_SHA" ]; then git -C sdl-src fetch --depth 1 origin "$SDL_SHA"; git -C sdl-src checkout --detach "$SDL_SHA"; fi
cmake -S sdl-src -B sdl-build -G Ninja -DCMAKE_TOOLCHAIN_FILE="$DEVKITPRO/cmake/Switch.cmake" -DCMAKE_BUILD_TYPE=Release -DSDL_SHARED=OFF -DSDL_STATIC=ON -DSDL_TESTS=OFF -DSDL_TEST_LIBRARY=OFF -DSDL_EXAMPLES=OFF -DSDL_HIDAPI_LIBUSB=OFF -DCMAKE_INSTALL_PREFIX="$ROOT/sdl-prefix"
cmake --build sdl-build --parallel "${JOBS:-6}"
cmake --install sdl-build
cmake -S dragoon -B runtime-build -G Ninja -DCMAKE_TOOLCHAIN_FILE="$DEVKITPRO/cmake/Switch.cmake" -DCMAKE_BUILD_TYPE=Release -DGCN_SYSTEM_SDL=ON -DSDL3_DIR="$ROOT/sdl-prefix/lib/cmake/SDL3" -DGCN_OVERLAY=OFF -DGCN_OPENXR=OFF -DDRAGOON_WARMUP=OFF
cmake --build runtime-build --target runtime_check --parallel "${JOBS:-6}"
python3 - <<'PY'
from pathlib import Path
import shutil
objects=Path('runtime-build').rglob('*.o')
selected=[p for p in objects if 'runtime_check.dir' in p.parts]
if len(selected)!=96: raise SystemExit(f'Expected 96 runtime objects, got {len(selected)}')
for p in selected:
    dest=Path('runtime-objects').joinpath(*p.parts[p.parts.index('runtime_check.dir')+1:]);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
PY
