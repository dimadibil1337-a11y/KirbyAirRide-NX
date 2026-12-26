# Kirby Air Ride NX

An unofficial native Nintendo Switch homebrew port of the 2003 GameCube game, based on the open-source [Dragoon](https://github.com/lunchbox-recomp/dragoon) static recompilation project. The original PowerPC program is converted locally to C and compiled for ARM64, with a GameCube-compatible runtime, OpenGL rendering and SDL3 input/audio on Horizon OS. No PC emulator or Android installation is needed.

**v0.1.2:** launch and smooth gameplay observed on a physical Switch Lite. Frame-rate measurements, full-game compatibility, local multiplayer and other hardware models have not yet been comprehensively tested.

## Build and play (Linux x86-64 / WSL2)

1. Download the **build kit** from [Releases](../../releases/latest) (open-source runtime cache, source and scripts; no game code). Extract it. Install Python 3.12+, Git and standard shell utilities. Internet access is needed for the pinned devkitPro toolchain. A few GB of free storage is needed.
2. Provide your own USA disc dump (GKYE01), an uncompressed ISO or CISO. NKit ISO worked for the initial test; a full restored ISO is recommended if disc reads ever fail. Only the supported `main.dol` SHA-1 `977533bb96e6a16e127946396489be1b4164ac42` is accepted. No ROM or DOL is supplied.
3. Run:
   ```bash
   bash build.sh '/path/to/your/Kirby Air Ride (USA).iso' --jobs 6
   ```
   The script downloads the pinned open-source cross-compiler, extracts your DOL, translates it, compiles the game, and outputs `output/switch/KirbyAirRide/KirbyAirRide.nro`.
4. Copy `output/switch` to the root of your SD card. Place **your own** ISO in `/switch/KirbyAirRide/rom/`. Launch the NRO via title takeover (hold R while opening an installed title), or create a HOME shortcut using [HomeTile](https://github.com/Amir-Ehsani/HomeTile-switch) or [NTON](https://github.com/rlaphoenix/nton). The optional `MAKE_NSP.cmd` helper operates with your local NTON installation and console keys. Keep keys private. A shortcut does not include or replace game data.

## Rebuild runtime from source

Clone this repository or extract its source archive, install CMake and Ninja, and run `bash build_runtime.sh`. The script uses the pinned SDL fork and devkitPro; no game is needed for this step. Then run `build.sh` with your own dump as above. The release build kit already contains the runtime-only object cache, so most users can skip rebuilding it.

## 0.1.2 changes

- Fixes a confirmed crash in the GameCube GX front-end startup: devkitA64's `pthread_detach` is unsupported. GX, XF, timing and audio tasks now use explicit native thread creation and completed thread reaping.
- Native exception reporting and C++ terminate logging.
- Switch-native compact guest RAM and ARAM, SDL3 gamepad and AudioOut, OpenGL, SD-card file I/O and memory-card saves.

If a crash remains, report the version and attach `kar-nx-error.log`, `kar-nx-crash.log` (if present), and the relevant Atmosphère crash report. Do not upload your ISO, DOL, generated game objects or keys.

## Credits and licenses

- [Dragoon](https://github.com/lunchbox-recomp/dragoon) (Lunchbox contributors, MIT), [gcn-recomp](https://github.com/lunchbox-recomp/gcn-recomp) (Ethan Nicholas, MIT; certain files MPL-2.0). Their original license notices and source are retained in `dragoon/`.
- [SDL3 Switch fork](https://github.com/p-sam/SDL/tree/656b5a746340a038803db61eb07d3ea40fba049f) (zlib license; see `SDL3-LICENSE.txt`) and devkitPro/libnx/Mesa contributors. See `PINS.txt` for exact revision IDs.
- Kirby and Nintendo are trademarks of their respective owners. This is a fan-made, independent project, not affiliated with Nintendo or HAL Laboratory. **No original game data or compiled game code is included.** Owners must supply their own dump and generate the NRO locally. Do not share generated game binaries or copyrighted assets.
