# FM-1 hardware map

Baseline: OPERATION OFFWORLD, 2026-12-12; chip and board headers in `felucca-bsp`, plus the recovery README.
This is a map of what the reviewed sources establish, not a datasheet. Check the exact revision you build against.
Evidence classes: CONFIRMED, STRONGLY SUPPORTED, INFERRED, HYPOTHETICAL, UNKNOWN.

## Compute and memory

| Item | Value | Evidence |
|---|---|---|
| SoC | JieLi **AC791N** / WL82 family | Package header `AC791N`; ROM boot identity `WL82 UBOOT1.00` (CONFIRMED) |
| CPU | 32-bit JieLi **pi32v2**, clang 4.0.1 toolchain, `r3` target | Toolchain docs; `fm1_open` README (CONFIRMED) |
| Cores | **2** (CPU0 + CPU1 worker) | `chip/fm1_cpu1.h` (CONFIRMED) |
| Clock | **360 MHz** stock; 320 MHz measured at boot under historical m-bootloader 1.2. Pinned application startup attempts to restore the stock clock | `chip/fm1_clock.h` measured 51.43 vs 45.71 instructions/µs; `docs/EXPERIMENTAL.md` (CONFIRMED) |
| Static RAM | **96 KiB** (128 KiB with WiFi) for `.data` + `.bss` | `include/fm1b_config.h`, fm1-base README (CONFIRMED) |
| Buffer pool | **336 KiB** (304 KiB with WiFi) | Same (CONFIRMED) |
| External RAM | None | fm1-base README (CONFIRMED) |
| Cycles per 256-frame block | ~2.09 million at 360 MHz / 44.1 kHz | Arithmetic (CONFIRMED) |

The flasher's "CPU at 96 MHz" is update-mode metadata, not the application clock.

## Flash

| Item | Value | Evidence |
|---|---|---|
| Type | 1 MiB SPI NOR, execute-in-place (XIP) | Recovery README (CONFIRMED) |
| Older units | JEDEC ID `0x856014`; commonly a Puya P25Q80 | A historical verified lab backup; HADAL README names P25Q80 (CONFIRMED ID, part name STRONGLY SUPPORTED) |
| Newer units | JEDEC ID `0xB36014`; UC25HQ80 | HADAL/NACHTFAHRT notes (STRONGLY SUPPORTED) |
| Chip key | `0x980F` | Recovery tooling (CONFIRMED) |
| App slot | `0x8DFBC` bytes (581,564 B) reported by the packager | `bsp/tools/fm1pkg.py` (CONFIRMED) |
| App region | `0x4000–0x92FFF` = 572 KiB | Recovery README (CONFIRMED) |

Exact region map and write rules are in the foundation [device safety](DEVICE-SAFETY.md) reference. Do not
infer spare capacity from a region's name.

## Display and controls

| Item | Value |
|---|---|
| Screen | **240 × 240** colour, ST7789-class, SPI1 (PC9 CLK, PC10 DO, PC7 CS, PC8 D/C) |
| Keys | **27** note keys, F3–G5, 16 white / 11 black |
| Buttons | **14**: FX SEL ENV LFO EDIT GLO HOME SAVE ARP SEQ PLAY REC OCT− OCT+ |
| Encoders | **7**: SELECT ALGORITHM PRESETS KNOB 1–4 |
| Key matrix | 11 columns × 6 rows, diode matrix, two 74HC595s (PA4 SER, PA3 SRCLK, PA1 RCLK); rows PA0, PA5–PA8, PB7 |
| LED matrix | 11 columns × 4 rows; key/panel LEDs; dim glow, breathing and mid-level modulation in hardware-driven pulse patterns |
| Velocity/pressure | Optional analog reads of key rows PA7/PA8 plus a probe of the top row through PA10; off by default |
| Calibration | Hold OCT− and OCT+ at power-on to teach buttons and knobs; kept in flash (`OBJ_PANEL`) |

## Audio

| Item | Value |
|---|---|
| Output | ALNK0 **I2S** to an external codec/amplifier, stereo |
| Format | Pinned BSP: signed Q23 in low 24 bits of sign-extended int32 words (L, R); verify exact revision |
| Rate | Typically **44.1 kHz**; the app chooses the block size (default 256 frames = 5.805 ms) |
| Transfer | Double-buffered DMA; the app fills one half in the ALNK0 interrupt while the other plays |
| Input | USB audio capture to computer (UAC IN); optional playback from computer (UAC OUT) |
| Codec part, amp, headphone detect | **UNKNOWN** in the reviewed material |

## USB, MIDI and radio

| Item | Value |
|---|---|
| USB | Full-speed device: USB-MIDI, USB audio (UAC in, optional out), optional CDC serial; app-controlled mass-storage disk mode; optional USB-MIDI **host** mode |
| ROM boot USB | VID `4C4A`, PID `8057`, disk `WL82 UBOOT1.00` |
| MIDI | USB and BLE in/out; TRS jack is **input only** (PH8 → UART1, 31 250 baud) |
| Bluetooth | JieLi's binary stack or fm1-base's own stack; BLE MIDI peripheral, optional central, optional A2DP audio out |
| WiFi | JieLi binary stacks + lwIP: Bluetooth or WiFi. Pinned fm1-base own stacks document both together; verify configuration and runtime |

## Sensing, time and power

| Item | Value |
|---|---|
| ADC | 10-bit SARADC: MASTER pot (PB6, ch4), battery divider (PB1, ch3), key rows (ch0/ch1) |
| Battery | `plat_battery()` 0–3, or 4 when a USB host powers the unit |
| Hardware RNG | Registers at `0x13B00` / `0x13B04` |
| RTC | P33 RTC domain exists; a battery-backed time-of-day API is **not verified** (UNKNOWN) |
| Timers | TIMER4 free-running from the 24 MHz crystal; TIMER5 10 kHz system tick |
| Interrupts | ALNK0 (11), SPI1 (16), UART1 (20), SARADC (24), SPI2 (37), TIMER5 (63), SOFT0 (120), exception (1) |
| Supplies | DC-DC + regulators; VDC14 and SYSVDD rails; battery operation; thermal limits **UNKNOWN** |

## Silicon quirks worth knowing

- **64-bit multiplies beside 16-bit loads** can corrupt a register on this core. Keep `int64_t` products in
  `noinline` helpers in hot fixed-point loops. See `felucca-bsp/docs/CPU.md`.
- **CPU1 shared-RAM misreads** are reported on some units. Fallback to one core is not enabled by default in
  the inspected configuration; configure and test it explicitly.
- **Flash erase/program stalls XIP.** Any save can stall code execution, including audio, regardless of which
  loop calls it.
