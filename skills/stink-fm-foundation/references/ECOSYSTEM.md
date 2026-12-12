# Firmware ecosystem and reuse map

The FM-1 community has produced a large, tangled family of firmwares. Release notes establish advertised
features, not implementation proof. Before copying anything, check the current upstream, its licence and its
exact revision.

## The two lineages

1. **The vendor line.** M-VAVE's stock V15/V16 firmware, and `fm1_open` V14, the vendor's open development kit:
   the JieLi AC79 SDK plus app sources for 8 sequencer tracks, 8 sample slots, 16 FX demos, a 128-voice
   DX7-compatible library, a sampler and MIDI routing. The app is GPLv3 with an FM1 SDK linking exception; the
   device engine ships as a binary SDK with separate terms. Use it when you need the stock engine or its formats.
2. **The Felucca line.** Felucca (GPL-3.0-only, no longer actively maintained), then `felucca-bsp` (MPL-2.0) and
   `fm1-base` (MPL-2.0). This is the default for a new standalone instrument: it is a clean platform with a host
   simulator, browser emulator, packaging and install tools.

fm1-base normally permits independent app licences under its file-level MPL-2.0 terms. Optional Ableton Link is GPL-3.0-only, and GPL combinations with JieLi binary libraries require applicable additional permissions. Felucca-derived GPL files retain their obligations. See the pinned licensing notes in SOURCES.md.
Do not mix incompatible licences or proprietary samples into one build.

## Instruments and what they demonstrate

Names in the reviewed collection. "Reuse" means an idea or approach worth studying, not source you may copy.

| Firmware | What it demonstrates | Reuse |
|---|---|---|
| AMB-1 | Generative ambient bed: Euclidean patterns, scales/chords, voice leading, drifting loops, freeze | The ancestor of many generators; emulator workflow |
| HADAL-1 | 15 dark worlds, 40 pictures, motifs, effects, second-core render with deadline governor | Load governor, world/picture architecture, persistence |
| ZENITH-1 | 8 ambient worlds, unequal-length tape loops, 24 effects, moving pictures | Long-form ambient structure |
| SAMSARA | Slow multi-hour ambient, 8-hour run at low CPU | Long-run stability evidence |
| NACHTFAHRT | Berlin School sequences, generated lead, granular cloud, "a knob the music moves" UI | Sequencer/lead architecture |
| NACHTBAR | Jazz backing: chords, piano phrases, brushes, sax-like lead | Idiom-specific generation |
| AISLING | Multi-device Irish session over a browser page; leader/follower roles; bodhrán groove | Multi-device protocol and role model |
| TESSERA | Large multi-engine workstation, voice BUDGET, 8 tracks, MIDI test build, Cosmati project sharing | Budget/governor, project layout, one-core reporting |
| CARAVEL | Sequencer-centric composition UI with readable message rendering | 240×240 UI patterns |
| FRASIL | Drone/glint/bass/lead; multi-channel USB audio; 8 macros; MIDI CC; visualizer | Macro engine, USB multi-channel, visual modes |
| PENUMBRA | Space-drone journeys; loop notes exported over MIDI | Loop-to-MIDI export |
| TOMBA | Evolving deep drone; also packaged for the MKE-P37 keyboard | Board porting path |
| JAMTRACK | Self-running backing jams, 160 factory jams, A/B form | Jam engine and form model |
| OFFWORLD (upstream) | 1980s film drone synth with a night-city film, freezable reverb, rain/thunder, MEMORY | Film renderer, cue transitions (unrelated to this mission's name) |
| MARIOTRONICS | ENO/FRIPP/RILEY/STOCKHAUSEN engines, samples, matrix modulation, Wi-Fi note source, external USB audio in, crash report | External audio, matrix, crash reporting |
| VISCERA-TAPE | Tape-machine visual language, VU meters, mixer faders | Visual design |
| REEL-1 | Architecture unknown; package and changelog pointer only | Check upstream |
| DARK-1 | Works on both flash variants (details not verified locally) | Check upstream |
| SLOOP | Verified release (details not verified locally) | Check upstream |
| MIN-1 | Architecture unknown; package only | Check upstream |
| InfeKt | Multi-BLE beta (details not verified locally) | Check upstream |

The collection is rich in packages and notes, thinner in source. Complete source bodies available locally in the
laboratory were HADAL-1, fm1-base/felucca-bsp and the vendor `fm1_open` kit.

## Upstream pointers

| Upstream | Role | Licence boundary |
|---|---|---|
| [m-vave/fm1_open](https://github.com/m-vave/fm1_open) | Vendor app, sequencer, sampler, DX7 engine, SDK | App GPLv3 + SDK exception; engine binary terms |
| [hugelton/Felucca](https://github.com/hugelton/Felucca) | Original community firmware | GPL-3.0-only |
| [hugelton/felucca-bsp](https://github.com/hugelton/felucca-bsp) | Chip/board drivers, loader, package tool | MPL-2.0 |
| [charlesvestal/fm1-base](https://github.com/charlesvestal/fm1-base) | Platform API, template, host, web, tools | MPL-2.0 |
| [sparky480v/hadal-1](https://github.com/sparky480v/hadal-1) | Advanced generative instrument | Check upstream |
| [charlesvestal/fm1-amb](https://github.com/charlesvestal/fm1-amb) | Ambient engine | Check upstream |
| [FartyPants/fm1-nachtfahrt](https://github.com/FartyPants/fm1-nachtfahrt) | Berlin School instrument | GPL-3.0 |
| [Quixotic7/MvaveFM1Unbricker](https://github.com/Quixotic7/MvaveFM1Unbricker) | Recovery and flash map | Check upstream |
| [jvitkauskas/m-flasher](https://github.com/jvitkauskas/m-flasher) | Firmware flasher | Check upstream |
| [kagaimiq/jl-uboot-tool](https://github.com/kagaimiq/jl-uboot-tool) | Chip protocol used by recovery | MIT |
| [kurogedelic/FM-1-transporter](https://github.com/kurogedelic/FM-1-transporter) | Hardware rescue when USB never enumerates | MIT |
| [JieLi AC79 SDK](https://gitee.com/Jieli-Tech/fw-AC79_AIoT_SDK) | Vendor SDK | Apache-2.0 (inspect exact revision) |

## Choosing a base

- **New standalone instrument, open source:** fm1-base on felucca-bsp.
- **Need the stock DX7 engine, sample formats or vendor app features:** `fm1_open`, respecting its split licence.
- **Reusing an existing instrument's musical engine:** start from that instrument's repository, keep its licence,
  and check its submodule pins.
- **Porting to another M-VAVE keyboard:** study TOMBA's MKE-P37 package and felucca-bsp's board layer; the
  hardware differs.

## Novelty discipline

Most "new" FM-1 features are an old feature with a new name or a new visual theme. Before claiming novelty,
name the existing firmware and feature you are compared with, and state precisely what behaves differently:
who decides, what is remembered, what changes over time, and what the player does that they could not do before.
