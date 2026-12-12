---
name: stink-fm-development
description: FM-1 firmware design, synthesis, generative behaviour, host simulator, browser emulator, native builds, regression tests and profiling. Requires stink-fm-foundation first.
---
# STINK.FM development
Load stink-fm-foundation first. Read its `references/ENGINEERING.md`, `FOUNDATION.md`, `SOURCES.md` and `KNOWLEDGE.md`. Use the location reported by the foundation skill; do not assume a machine-specific path. Load stink-fm-device-safety for packaging, storage or device work.

Identify the exact project revision, licence, scope, dirty changes, target and test baseline. Prefer fm1-base/felucca-bsp for a new instrument when appropriate; inspect existing source before choosing. Reuse working audio/UI/storage APIs. Keep clean upstream reference and do not overwrite unrelated changes.

Prototype the smallest audible behaviour on the host, use deterministic seeds, bounded state and queues, safe note-off handling, clipping/DC checks and repeatable tests. No allocation, blocking or storage work in the audio ISR. Respect scheduling and shared-memory publication. Start single-core; measure full static, pool, flash and peak CPU budget. Test controls, audio, regressions and persistence as applicable.

Use upstream-documented build and test commands for the selected revision. Distinguish simulation, native compile, hardware runtime and subjective listening. Save evidence and checksums, record skipped tests and limits; no physical install or disruptive USB action without separate approval.

For memory/pool or CPU issues, read DSP.md, TESTING.md and foundation ENGINEERING.md; inspect the actual map and measure before/after. For packaging, read TOOLCHAIN.md and TESTING.md plus device safety even if no installation is planned.

For a musical reference or an artistic brief, read AUDIO-INFORMED.md and GENERATIVE.md; verify actual audio access, preserve originality and obtain separate human listening acceptance.

## References (read what the task needs)

| Reference | Use |
|---|---|
| [TOOLCHAIN.md](references/TOOLCHAIN.md) | Prerequisites, `fm1.toml`, build commands, outputs, packaging, install, common failures |
| [DSP.md](references/DSP.md) | Render contract, buffer format, timing budget, voice architecture, fixed point, effect memory |
| [INTERFACE.md](references/INTERFACE.md) | 240×240 screen, gfx/fonts, panel, LEDs, velocity/pressure, screen reader |
| [CONNECTIVITY.md](references/CONNECTIVITY.md) | USB MIDI/audio/host/disk, MIDI ports, Bluetooth, WiFi |
| [STORAGE.md](references/STORAGE.md) | Store objects, A/B and CRC, data windows, wear, preset formats, backup |
| [AUDIO-INFORMED.md](references/AUDIO-INFORMED.md) | Reference audio, musical intent, iterative listening and original composition |
| [GENERATIVE.md](references/GENERATIVE.md) | Agent societies, clocks, motif memory, call-and-response, evolutionary and negative-space design |
| [TESTING.md](references/TESTING.md) | Host simulator commands, browser emulator, profiling, deterministic regression, acceptance scenarios |

If a reference is missing, report the blocker instead of guessing.
