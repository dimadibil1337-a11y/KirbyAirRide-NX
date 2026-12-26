# v0.1.2 — first working Switch Lite build

Physical Switch Lite launch and subjectively smooth gameplay confirmed by a tester. This release fixes the verified GX thread startup crash by eliminating unsupported pthread_detach calls, and includes the runtime-only builder. Native ARM64; no PC emulation.

Download the build kit, provide a lawfully obtained USA GKYE01 disc image and run `bash build.sh /path/to/game.iso`. No game data or game executable is included. Read the README for setup and requirements. Exact FPS and complete compatibility remain unverified.
