# Engineering guide

Read [FOUNDATION.md](FOUNDATION.md), [HARDWARE.md](HARDWARE.md), [SOURCES.md](SOURCES.md) and
[DEVICE-SAFETY.md](DEVICE-SAFETY.md). Prefer native fm1-base interfaces for custom apps; upstream APIs are not
frozen. Implementation detail lives in the stink-fm-development references.

## Development stages

1. **Establish the brief and baseline.** Exact source revisions (including submodules), licence/attribution,
   baseline tests, working-tree state and target hardware variant. Keep a separate derivative branch; preserve
   upstream.
2. **Choose the smallest host proof.** Use existing DSP and platform functions. Define the control mapping,
   audible success criteria, event queue and bounded state. Seed deterministic tests separately from musical
   randomness.
3. **Test musical invariants.** Note-on/off pairing, voice stealing, silence/transport, parameter bounds,
   maximum load, clipping/DC/feedback, queue overflow, state round trips and UI. Exercise extreme values and
   long soaks. Host test success does not guarantee hardware timing.
4. **Build the native package without touching hardware.** Inspect linker/map and package checks. If applicable
   verify the browser renderer and the actual UI, including controls and legibility. Record warnings and baseline
   regressions; never hide failures.
5. **With separately approved device access**, measure worst-case audio-block CPU, xruns, input responsiveness,
   display/USB load and battery/radio behaviour as relevant. With separately approved writes, test persistence and
   recovery planning; power-loss tests only on disposable/authorized state. Subjective listening is independent.
6. **Document** exact commands, revision, dependencies, hashes, tests, limitations, source licence and next step.

## Resource discipline

Budget platform overhead, static RAM, pool, audio buffers, flash image and peak CPU before adding effects.
Use fixed or bounded allocations outside the render. No blocking, dynamic allocation, storage, UI rendering or
unbounded loops in the audio ISR; `app_tick` is also interrupt context. Test queue producer/consumer publication,
note-off overflow and time wrap. **XIP flash erase/program can stall execution regardless of where the save is
called from**, so test or avoid saves during audio.

In inspected fm1-base `include/plat.h`, `PLAT_STORE_MAX` is **3840 bytes** per object. Use
`plat_store_save/load` and room queries; storage uses A/B copies, CRCs and shared sectors. A/B copies, metadata,
live objects, wear and power-loss semantics reduce the nominal capacity. Multi-object consistency needs a design;
do not assume one atomic journal. Never write factory regions.

## Capacity arithmetic (examples, not allocations)

| Quantity | Arithmetic | Result |
|---|---|---|
| Raw store range `0x97000–0xDFFFF` | `0x49000` bytes | 299,008 B = 292 KiB |
| 292 KiB at 44.1 kHz, 16-bit mono | 299,008 / 88,200 | ~3.39 s |
| 284 KiB at 44.1 kHz, 16-bit mono | 290,816 / 88,200 | ~3.30 s |
| 284 KiB at 22 kHz, 8-bit mono | 290,816 / 22,000 | ~13.2 s |
| 128 KiB journal, 4 KiB records | 131,072 / 4,096 | 32 records |
| ... at one record per 10 min | 32 × 10 min | 320 min (~5 h 20 min) |

Those figures are before metadata, A/B overhead and compression; actual usable payload is smaller. The often
quoted "~564 KB free" is a sum of app-slot slack and nominal store size, not one contiguous or factory-safe
allocation.

## Fixed-point rules

- The build rejects soft-double code. Use integer/fixed-point maths; inspect `fastmath.h` for what exists.
- Keep 32×32→64-bit multiplies in `noinline` helpers when 16-bit loads share the loop on pi32v2 (a documented
  silicon/codegen quirk). See `felucca-bsp/docs/CPU.md`.
- Avoid division in the sample loop; precompute reciprocals.
- Clamp and DC-block every feedback path.

## Evidence levels

Keep these separate in every report:

1. **Static/offline checks** (Markdown, installer, manifest).
2. **Host simulator** (same app code, simulated hardware, WAV/PNG output).
3. **Browser emulator** (same engine, real UI in WASM).
4. **Native firmware build** (compiles and packages; proves nothing about behaviour).
5. **Hardware runtime** (requires separate approval; measured, not inferred).
6. **Subjective listening** (human judgement, not an objective render).

Never call a firmware ready because it compiles. Mark hardware and listening as untested when not done.

## Handoff

Use the evidence template in [KNOWLEDGE.md](KNOWLEDGE.md). Report changes, measured outcomes, unverified
assumptions, failures and the next safe step. Keep private device data out of shared repositories.
