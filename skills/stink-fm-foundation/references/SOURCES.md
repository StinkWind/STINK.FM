# Source map and credits

Start at the exact project version; the sources below are upstream pointers, not bundled dependencies. URLs may
move. Do not treat every release as tested. Cite the exact upstream commit/path with each new claim.

## Core platform and vendor material

| Upstream | Use |
|---|---|
| [M-VAVE fm1_open](https://github.com/m-vave/fm1_open) | Vendor application, SDK and reference build; inspect separate binary/engine licences. A reviewed stock package is `sdk/firmware/FM-1_015.fwsc` at commit `b178ac4` |
| [Felucca](https://github.com/hugelton/Felucca) | Original community firmware and synthesis reference; GPL family. Reviewed release: 1.8.5 |
| [felucca-bsp](https://github.com/hugelton/felucca-bsp) | Low-level device drivers, clock, input, audio, CPU1, packaging |
| [fm1-base](https://github.com/charlesvestal/fm1-base) | Platform API, template, host, browser, install tools; MPL-2.0 per inspected README |
| [JieLi AC79 SDK](https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK) | Vendor SDK; inspect the exact revision and redistribution terms. Reviewed branch: `AC79NN_SDK_V1.2.1_2023-12-13` |

## Instruments and examples

| Upstream | Use |
|---|---|
| [HADAL-1](https://github.com/sparky480v/hadal-1) | Advanced generative instrument, governor, build/test examples |
| [AMB-1](https://github.com/charlesvestal/fm1-amb) | Ambient generative engine and controls |
| [NACHTFAHRT](https://github.com/FartyPants/fm1-nachtfahrt) | Ambient/drone lineage and host/emulator reference |
| [ZENITH-1](https://github.com/sparky480v/zenith-1) | Long-form ambient structure |
| [SAMSARA](https://github.com/tomorrowsman/fm1-samsara) | Slow multi-hour ambient |
| [TESSERA](https://github.com/Rastapopolix/tessera) | Workstation-scale instrument and budget management |
| [FRASIL](https://github.com/styvesgoupil/frasil) | Multi-channel USB audio, macros, visualizer |
| [AISLING](https://github.com/stephencummins/fm1-aisling) | Multi-device session roles |
| [OFFWORLD](https://github.com/swtdr34mz-afk/OFFWORLD) | Film renderer and drone synth (unrelated to the STINK.FM mission name) |
| [MARIOTRONICS](https://github.com/mongio/Mariotronics-FM1) | External USB audio input, matrix modulation |
| [JAMTRACK](https://github.com/Philip-Bos/jamtrack-fm1) | Self-running backing jams |
| [PENUMBRA](https://github.com/MadMooneyham/Penumbra) | Space-drone journeys, loop MIDI export |
| [TOMBA](https://github.com/pour-over/tomba-fm1) | Drone; MKE-P37 board port |

## Recovery and tooling

| Upstream | Use |
|---|---|
| [MvaveFM1Unbricker](https://github.com/Quixotic7/MvaveFM1Unbricker) | Recovery map, compatibility, app-only vs full restore |
| [m-flasher](https://github.com/jvitkauskas/m-flasher) | Firmware flasher; see its safety documentation |
| [jl-uboot-tool](https://github.com/kagaimiq/jl-uboot-tool) | Chip protocol used by recovery (MIT) |
| [FM-1-transporter](https://github.com/kurogedelic/FM-1-transporter) | Hardware rescue when the unit never enumerates on USB (MIT) |
| [m-bootloader](https://github.com/jvitkauskas/m-bootloader) | Alternative bootloader; clock-setup reference (MIT). Not a routine change |

## Libraries credited by the ecosystem

| Upstream | Use |
|---|---|
| [Optimist](https://github.com/w0ts/optimist) | Henri David's Bluetooth stack used by fm1-base's own-stack option (MPL-2.0) |
| [sea-codec](https://github.com/Daninet/sea-codec) | Sample compression used by several firmwares (MIT) |
| [Felucca-Engines](https://github.com/hugelton/Felucca-Engines) | Synthesis engines used by Felucca (MIT) |

## Required reading for a specific task

Read the project's `README`, `BUILDING.md`, `LICENSING.md`, `CREDITS.md`, and the selected platform's
`include/plat.h`, `include/fm1b_config.h` plus the BSP's `chip/fm1_clock.h`, `chip/fm1_cpu1.h`,
`boards/fm1/fm1_input.h`, `boards/fm1/fm1_audio.h`. For package constraints inspect `fm1pkg.py` and the chosen
build system. HADAL's `BUILDING.md` and tests are a worked example. The recovery README,
`UNBRICK-GUIDE.md` and `TRANSPORTER-GUIDE.md` are required for any related plan.

Other reviewed release families include SAMSARA, ZENITH, DARK-1, OFFWORLD, REEL-1, SLOOP, FRASIL, TESSERA,
MARIOTRONICS and VISCERA-TAPE. Release notes establish advertised features, not implementation proof. Check
current upstream and licence before copying anything. No third-party source or assets are included here.

## Credits

Thanks to M-VAVE and JieLi for the hardware and SDK, and to hugelton/Hügelton Instruments, Charles Vestal,
Sparky480v, Quixotic7, FartyPants, Philip Bos, Rastapopolix, styvesgoupil, Stephen Cummins, Mongio, MadMooneyham,
pour-over, swtdr34mz, tomorrowsman and the rest of the FM-1 firmware community. STINK.FM is independent and is
not affiliated with M-VAVE or JieLi.
