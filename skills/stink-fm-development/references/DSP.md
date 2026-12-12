# DSP and audio architecture

Read the foundation skill's `references/HARDWARE.md` and `references/ENGINEERING.md` first. This is a practical map of the fm1-base audio model, not a synthesis textbook.

## The render contract

```c
void app_render(int32_t *lr, uint32_t n, uint32_t gain_q12);
```

- Called from the **ALNK0 interrupt** for each free DMA half. `n` is frames (default `APP_BLOCK` = 256).
- `lr` is interleaved stereo: two 32-bit words per frame (L, R), **signed Q23 in the low 24 bits, sign-extended** in the pinned BSP revision; verify the chosen platform contract (not shifted left by eight). Write every word you own; do not leave stale audio.
- `gain_q12` is the MASTER position as gain (0..4096). Apply it where the design says (the platform's default is `APP_GAIN(m) = m*m >> 12`).
- Return before the DMA half runs out. The pending/acknowledge helpers in `fm1_audio.h` (`fm1_audio_pending`, `fm1_audio_ack_half`, `fm1_audio_free_half`) belong to the platform, not the app.

**Never in the render (or in `app_tick`, which is also interrupt context):** dynamic allocation, file/storage access, flash erase or program, blocking waits, unbounded loops, screen drawing, logging that can block.

## Timing and budget

| Quantity | Value |
|---|---|
| Rate | 44.1 kHz typical |
| Block | 256 frames |
| Half-buffer period | 5.805 ms |
| Cycles at 360 MHz | ~2.09 million per half |
| Overload hook | `APP_OVERLOAD` at >90 % of the render budget |

The cycle count is a ceiling, not a guarantee: interrupt entry, DMA, cache and flash stalls, the platform, and the second core's handshake all consume it. Measure the real peak.

## A voice architecture that fits

A practical pattern for a small instrument:

```
note event -> voice allocator (priority, age, fade-steal)
           -> per-voice oscillator/modulator -> envelope -> filter (optional)
           -> pan/level
           -> mix bus -> send effects -> master -> limiter -> output
```

- Keep each voice's state in a fixed struct; no allocation after init.
- Use an integer phase accumulator (32-bit) and a table or polynomial oscillator.
- Envelopes: one-pole or segmented integer envelopes. Avoid per-sample division; precompute increments.
- Voice stealing: fade the stolen voice over a few ms; never cut to zero (clicks).
- Note-off pairing: every note-on path must have exactly one note-off path, including panic, voice steal and transport stop.
- A voice is a budget item: measure cycles per voice per sample before promising a polyphony.

## Fixed point

- The build rejects soft-double code. No `float`/`double` in the firmware unless the selected project explicitly allows it.
- Prefer Q31/Q15 with 64-bit intermediates only where needed.
- On pi32v2, a 32×32→64-bit multiply inlined beside 16-bit loads can corrupt a register. Put the product in a `noinline` helper in hot loops (`felucca-bsp/docs/CPU.md`).
- Clamp every feedback path; DC-block with a one-pole high-pass; keep integrators bounded.

## Effects and memory arithmetic

The pool is 336 KiB (304 with WiFi). Worked examples, before overhead:

| Buffer | Bytes |
|---|---|
| 1 s stereo 16-bit delay | 44,100 × 2 × 2 = 176,400 B |
| 0.8 s stereo 16-bit delay | ~141 KB |
| 0.5 s stereo 16-bit delay | ~88 KB |
| 8 grains × 4,096 samples × mono 16-bit | ~64 KB |
| 4,096-sample FFT window (32-bit) | 16 KB |

Long reverbs and echoes must be sparse networks, multi-tap structures or flash-backed, not naive full-length stereo buffers. State your arithmetic in the design.

## Synthesis families that are realistic

- **FM / phase modulation:** 2–6 operators, feedback on one operator. Cheap and expressive.
- **Subtractive:** saw/pulse + state-variable or ladder filter. Watch resonance stability.
- **Wavetable / additive:** table lookup, crossfade. Watch aliasing.
- **Sample playback:** short samples from the app image or the store; resample with interpolation.
- **Granular:** feasible with a few KB per grain; source material from flash or the image.
- **Modal / physical modelling:** banks of resonators; the pool can hold delay lines.
- **Formant / choir:** parallel bandpass banks driven by a glottal source.
- **Noise / texture:** filtered noise, sample-and-hold, feedback networks.

Choose the smallest engine that produces the musical behaviour you need. The FM-1 has no fixed polyphony; it has a cycle budget.

## Second core

`cpu2 = true` lets the render hand one job at a time to CPU1 (`plat_cpu2_run/wait`). Some units misread shared RAM. `FM1_CPU1_FALLBACK` defaults to **0** in the inspected header: without `cpu2_fallback = true`, a failure can restart the FM-1. Configure fallback explicitly, test on the actual unit, and keep one core the default for new work.

## Profiling and load

- `plat_cpu_pct()`: audio load as a percentage of the render budget.
- Track peak load in application-owned bounded state, sampling in the appropriate context; do not assume a public peak API.
- `plat_xruns()`: device missed halves since boot; the inspected host implementation returns zero.
- `plat_ticks24()`: elapsed timing using unsigned subtraction of two reads at 24 ticks/µs (wrap-safe for intervals shorter than one wrap). Check the exact platform header.
- Test at maximum voices, maximum effects, maximum UI activity and worst-case MIDI. Average load is not peak load.

## A minimal, testable audio proof

1. One sine voice, note-on/off from a host script, no effects.
2. Add an envelope and a second voice; verify no click and no stuck note.
3. Add the effect chain; check peak and DC with a WAV analysis.
4. Add the voice allocator stress case (more notes than voices).
5. Only then add the generative layer.

Record WAV hashes for deterministic seeds; compare before/after each change.

## Related references

- [INTERFACE.md](INTERFACE.md) for the panel, LEDs and screen.
- [TESTING.md](TESTING.md) for host emulator commands and profiling.
- [GENERATIVE.md](GENERATIVE.md) for musical structure above the DSP.
