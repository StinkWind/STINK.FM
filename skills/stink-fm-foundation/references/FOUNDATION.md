# FM-1 technical foundation

Baseline: OPERATION OFFWORLD research, 2026-12-12, source inspection plus local historical build/backup
evidence. Not a universal hardware specification. Read [HARDWARE.md](HARDWARE.md) for the detailed hardware
map, [ECOSYSTEM.md](ECOSYSTEM.md) for firmware lineages and reuse, [SOURCES.md](SOURCES.md) for upstream
pointers, [KNOWLEDGE.md](KNOWLEDGE.md) for the evidence ledger, [ENGINEERING.md](ENGINEERING.md) and
[DEVICE-SAFETY.md](DEVICE-SAFETY.md) when applicable.

| Item | Baseline | Evidence / qualification |
|---|---|---|
| SoC | JieLi AC791N / WL82, pi32v2 32-bit, dual core | BSP chip headers, packaging and ROM identity |
| Clock | 360 MHz stock; historical m-bootloader 1.2 boot clock 320 MHz | Pinned `fm1_clock.h`: application startup can restore 360 MHz; verify actual runtime |
| Static RAM | 96 KiB, 128 KiB with WiFi | `fm1b_config.h`; actual linker limits |
| Buffer pool | 336 KiB, 304 KiB with WiFi | Includes platform allocations |
| NOR flash | 1 MiB XIP; older `0x856014`, newer `0xB36014` | Recovery README; check the actual unit |
| Display | 240 × 240 SPI ST7789-class | BSP LCD code |
| Panel | 27 keys F3–G5, 14 buttons, 7 encoders | Input header; optional analog touch rows, not a uniform pressure guarantee |
| LED matrix | 11 columns × 4 rows; key/panel LEDs; dim/breath modulation | Input header |
| Audio | External I2S codec, stereo, typically 44.1 kHz / 256 frames | Audio/config headers; exact codec unknown |
| USB | MIDI and audio device, optional CDC and experimental MIDI host; app disk mode | Platform docs; host OUT not established |
| MIDI | TRS input only; USB/BLE bidirectional when configured | Platform UART/docs |
| Radio | BLE MIDI, optional central/A2DP; WiFi | JieLi binary stacks are mutually exclusive; pinned own stacks document coexistence |
| ADC/RNG | Master, battery, optional touch rows; hardware RNG | BSP ADC/BLE headers |
| Time | 24 MHz crystal, timer counters; P33 RTC domain | No verified battery-backed time-of-day API |

## Software lineages

Vendor `fm1_open` uses the stock app, sequencer/sample features and DX7-compatible engine; some engine/SDK
parts are binaries with separate terms. The Felucca lineage enables custom standalone applications, then
felucca-bsp and fm1-base provide hardware abstraction, host simulation, browser emulation and packaging.
These are different application interfaces. Choose based on the task, not the brand. There is no fixed
hardware voice count: DSP, buffers, scheduling and effects set polyphony.

## Execution model

fm1-base applications commonly implement `app_init`, `app_frame`, `app_render`, `app_tick` and `app_config`
(check signatures in the selected revision). Main UI ~60 Hz; `app_tick` is a 1 kHz interrupt; audio render runs
in the ALNK0 interrupt over DMA double buffers. At 44.1 kHz / 256 frames, each half takes ~5.805 ms; at the
documented 360 MHz that is ~2.09 million cycles before overhead. A cycle count is a theoretical ceiling, not a
guaranteed app budget. The main loop is appropriate for slower symbolic decisions; use bounded event
publication and test concurrency.

CPU1 exists but some units misread shared RAM; fallback is not automatically enabled in the inspected
configuration. Prefer a single core until measured; explicitly verify guard, timeout and fallback
(`FM1_CPU1_FALLBACK` in the inspected header). Do not increase the clock or replace the loader for performance.

## Boundaries

Radio configurations, voice count, USB features and block length are software/resource decisions, while
pinout, screen, flash size and external codec are physical constraints. Exact codec, thermal limits, reliable
RTC, newer-flash recovery and USB host OUT remain open. Never claim the device computes while powered off.
Generative behaviour, physical modelling, evolving motifs and LED-based interaction are design opportunities,
not verified implementations.

## Reading order for a fresh agent

1. This file, then [HARDWARE.md](HARDWARE.md).
2. [SOURCES.md](SOURCES.md), then the exact upstream README/BUILDING for the project revision.
3. [ENGINEERING.md](ENGINEERING.md) before proposing work; [DEVICE-SAFETY.md](DEVICE-SAFETY.md) before any device,
   storage or recovery decision.
4. [ECOSYSTEM.md](ECOSYSTEM.md) before choosing a base or claiming novelty.
5. [KNOWLEDGE.md](KNOWLEDGE.md) for corrections that supersede earlier notes.
