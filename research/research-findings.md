# R&D records 03–04 / Opportunities and limits

Edited research digest of SubQ's original investigation. The detailed hardware, DSP and engineering references are normative for the toolkit; this document captures the research reasoning, not authority to modify a device.

## 03 — The unexplored potential

The original investigation identified a useful asymmetry: control-rate symbolic decisions can be relatively inexpensive compared with audio-rate synthesis. This is a design hypothesis to measure, not a proven CPU budget.

| Research area | Opportunity | Unresolved question |
|---|---|---|
| Autonomous layers | Each musical part can choose entry, response and rest | Does the ensemble develop coherently rather than produce random notes? |
| Independent clocks | Unequal rhythmic periods and phase relationships | Does harmony remain intentional over long cycles? |
| Motif memory | Compact symbolic history, altered returns | Can listeners recognise a transformed phrase? |
| Orchestration | Voice requests, allocation and density governors | Do peaks remain within measured budgets? |
| Feedback synthesis | Short filtered delay networks and nonlinearities | Stability, DC and runaway gain |
| Physical modelling | Coupled resonant bodies and plucked models | Tuning, computational load, stability |
| Granular processing | Short source material, bounded grain buffers | Actual usable storage and memory overhead |
| Peripheral inputs | Battery, pressure, MIDI, RNG, LED feedback | Which inputs are supported in the selected revision? |

The research found no verified battery-backed time-of-day API. USB host OUT, actual codec details, dual-core reliability on other units and hardware modifications remain open. Multi-device musical interaction is a research direction, not an existing feature certified here.

## 04 — Limitations and headroom

| Limit | Research implication |
|---|---|
| 1 MiB NOR flash | Use pinned package and linker limits; never assume unused address space is safe |
| 96 KiB static / 336 KiB pool (non-WiFi baseline) | Account for platform allocations, state, effects and shared buffers |
| 256-frame nominal audio half | About 5.8 ms; roughly 2.09 million cycles at documented 360 MHz before overhead |
| Second-core variance | Default to one core; explicitly configure and verify fallback |
| 240×240 SPI display | Test partial redraws and UI load; exploit LEDs where appropriate |
| Flash endurance and XIP stalls | Bounded, tested persistence; no audio-ISR writes |
| Radio memory constraints | JieLi binary stacks exclude coexistence; pinned own stacks document both. Check actual configuration and budget. |
| TRS MIDI input | Do not claim physical TRS output; verify USB/BLE alternatives |

Illustrative historical HADAL build: image 299,532 B; static 55,096 B; pool 327,832 B. This is compile evidence, not runtime CPU or universal capacity.

### Errata retained from the research audit

- The nominal community store span is 292 KiB, not 284 KiB; actual usable capacity is lower and depends on allocation, A/B overhead and existing objects. The original aggregate free-space estimate is not a contiguous or factory-safe allocation.
- 284 KiB holds about 3.30 seconds of 44.1 kHz PCM16 mono, not 6.5 seconds. A raw 128 KiB journal with 4 KiB records at ten-minute intervals holds about 5 h 20 min before overhead, not 53 hours.
- The inspected store API caps a payload at 3,840 B. Do not use a 4 KiB payload.
- The pinned BSP documents signed low 24 bits in int32 words, not left-justified samples; verify the exact audio contract.
- A main-loop save can still stall XIP or interfere with audio. Moving work outside the ISR does not establish hard real-time safety.
- The stock clock and CPU1 fallback claims are version-specific. No overclocking, flash expansion or bootloader replacement is required or recommended here.

See the [living evidence ledger](../skills/stink-fm-foundation/references/KNOWLEDGE.md) for source-specific corrections and the [development reference](../skills/stink-fm-development/references/DSP.md) for measured implementation practice.
