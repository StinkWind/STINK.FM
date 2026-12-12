# R&D record 02 / Historical ecosystem survey

Extracted from SubQ's 12 December 2026 research report, Phase 02. Private prototype material and identifying local references omitted. The version-specific descriptions below preserve the research snapshot; later evidence supersedes historical claims (notably radio coexistence and runtime clock). See the corrected technical references; advertised features, subjective strengths, resource estimates and source inspection are not equivalent to independent tests. Consult the [corrected ecosystem map](../skills/stink-fm-foundation/references/ECOSYSTEM.md) and [source map](../skills/stink-fm-foundation/references/SOURCES.md) before making implementation or licence decisions. No attribution or novelty claim here is a universal guarantee.

# PHASE 02 — REVERSE ENGINEER THE EXISTING ECOSYSTEM

## 2.1 Two lineages, one machine

Everything in the collection descends from one of two trees:

1. **M-VAVE's own line.** The stock V15/V16 firmware, and `fm1_open` V14, the vendor's open kit: the JieLi AC79 SDK plus the app sources (8 sequencer tracks, 8 sample slots, DX7 voice library, sampler, MIDI routing). The app is GPLv3 with an SDK linking exception; the device engine is a binary SDK under separate terms. This is the reference for what the hardware was designed to do.
2. **The Felucca line.** Felucca (GPL-3.0, no longer actively maintained), then `felucca-bsp` (MPL-2.0) and `fm1-base` (MPL-2.0), which almost every modern community firmware builds on. It supplies the platform, the host simulator and the browser emulator, the installer and the packaging.

The practical consequence: a new instrument should be built on the Felucca line unless it needs the stock DX7 engine or the vendor's sample formats. The platform is where the leverage is.

## 2.2 Firmware profiles

### The vendor line

**Stock V15 / V16** (M-VAVE)
- *Architecture/features:* 8-track sequencer, 8 sample slots, 128-voice DX7 library in four groups, FM engine, arpeggiator, effects, MIDI USB/DIN/BLE, project/sample storage.
- *Strengths:* complete, stable, the intended product; the DX7 voice format is a real asset.
- *Resources used:* the whole stock layout, including the factory voice bank and settings store.
- *Not exploited:* almost nothing experimental; no generative agency, no second-core work, no custom UI.
- *Limits:* closed engine binary; the app is open but the DSP core is not.
- *Source/reuse:* `fm1_open` app sources and `presets.c` are reused by community firmwares (NACHTFAHRT credits them); the package format is the reference for `.fwsc`.

**Felucca 1.8.5** (Hügelton Instruments, GPL-3.0)
- *Architecture:* the original community multi-engine synth with a sequencer, web editor and the Hügelton sample pack, on felucca-bsp.
- *Strengths:* the deepest single-instrument design; web editor; the origin of the platform.
- *Not exploited:* it is no longer maintained; Bluetooth/WiFi and the newer BSP features postdate it.
- *Reuse:* engines (MIT `Felucca-Engines`), UI patterns, the project format lineage.

### The Felucca-line instruments

**AMB-1 1.3.3** (Charles Vestal)
- *Architecture:* generative ambient engine on fm1-base: Euclidean patterns, scales and chords, voice leading, drifting loops, freeze, four knobs. Host simulator and browser emulator.
- *Strengths:* musically coherent, light, reliable; the common ancestor of SAMSARA, ZENITH-1, NACHTFAHRT and others.
- *Resources:* one core, modest CPU, USB audio; no radio.
- *Not exploited:* no shared-memory agents, no cross-session musical memory beyond saved projects, no second-core work in the local build.
- *Limits:* layered generator rather than interacting voices.
- *Source:* `github.com/charlesvestal/fm1-amb` (open). *Reuse:* the generative core, scale/voice-leading code, the emulator workflow.

**HADAL-1 1.0.1** (Polystellarflow, MPL-2.0)
- *Architecture:* 15 dark worlds, 40 full-screen pictures, drones/choirs/bells/creatures, FX menu, motif system, second-core rendering with a deadline-based load governor, 15-world traversal.
- *Strengths:* the most complete "autonomous instrument" in the collection; excellent performance engineering under load; strong visual identity.
- *Resources:* 299 532 B image, 55 096 B RAM, 327 832 B pool (the local COMPACT build log); CPU governor; CPU1 for bells/creatures.
- *Not exploited:* world state is saved per project, not accumulated as long-term memory; no interaction between independent agents beyond the world rules.
- *Limits:* MPL-2.0; the second core can be barred on unstable units.
- *Source:* local mirror of the full source. *Reuse:* the load governor, the second-core pattern, the world/picture architecture, the persistence model.

**ZENITH-1 1.0** (Polystellarflow)
- *Architecture:* AMB-1-derived generative ambient machine; 8 worlds, 40+ sounds, 24 effects, moving pictures, unequal loops (13/17/23/29 beats, Music for Airports style), Euclidean percussion, lead.
- *Strengths:* a mature ambient experience; good use of long-form structure.
- *Not exploited:* again, fixed musical roles rather than agents that negotiate.
- *Source:* `github.com/sparky480v/zenith-1`. Metadata declares both flash IDs.

**SAMSARA 1.0.0** (Tomorrow's Man)
- *Architecture:* a fork of AMB-1 for slow meditative ambient that evolves over hours: choir pad, bells, gliding bass, tape echo, wandering plate; four pieces and four knobs (Mood, Density, Drift, Space).
- *Strengths:* tested 8 hours with no dropouts, CPU/peak at 40 or under; the voice guard was never needed. A good proof of the long-run stability of the platform.
- *Not exploited:* long-run state does not appear to persist across power cycles as memory.
- *Source:* upstream `tomorrowsman.github.io/fm1-samsara`.

**NACHTFAHRT 1.0.2** (Cranky Man, GPL-3.0)
- *Architecture:* generative 1970s Berlin School instrument: sequences, generated lead, granular cloud following JIANT, NIGHTFART strings, filter motion, density drift, arc page. Based on DUB-1, itself based on AMB-1.
- *Strengths:* strongly idiomatic; a real generative lead with call-and-response; the Lead-in control lets the player take over.
- *Resources:* USB audio, no radio; second core not claimed.
- *Not exploited:* one idiom; the generative lead answers a theme but does not retain a long history.
- *Reuse:* the sequencer/lead architecture, the "knob the music moves" UI idea.

**NACHTBAR 0.9.99-nightly** (Cranky Man)
- *Architecture:* a sibling of NACHTFAHRT for late-night jazz: chord pads, piano phrases, brushes, sax-like lead, chord page.
- *Strengths:* a different musical idiom on the same base; chord-driven.
- *Limits:* nightly build; not a free-running ambient generator.

**AISLING 1.9** (Stephen Cummins)
- *Architecture:* generative Irish ambient/folk; multiple FM-1s (or FM-1 + SMK-37 Elite) seated as musicians in a "session" through a Chrome/Edge page (SESH); leader/follower chords and beat; bodhrán groove; solo passing.
- *Strengths:* the most social firmware in the collection; multi-device music without hardware changes.
- *Not exploited:* the session needs a computer as the hub; the devices do not form their own mesh.
- *Reuse:* the leader/follower protocol, the role model, the SESH vocabulary.

**TESSERA 3.7.7** (Rastapopolix)
- *Architecture:* a large multi-engine synth/sequencer with a voice BUDGET, a MIDI test build, 8 tracks, project formats shared with the Cosmati plugin, CPU-core display, FM6 and ORACLE engines.
- *Strengths:* the most workstation-like instrument; excellent resource governance; honest release notes about what was not tested.
- *Not exploited:* it is a conventional instrument, not an autonomous one.
- *Reuse:* the budget/governor design, the project layout, the one-core fallback reporting.

**CARAVEL 2.1.1** (Bonszai Music)
- *Architecture:* a sequencer-centric composition instrument with layer titles, sequence tools, random notes, a build header.
- *Strengths:* the UI as a readable instrument; good message rendering on a tiny screen.
- *Not exploited:* no generative agency.
- *Reuse:* UI patterns for the 240×240 screen.

**FRASIL 3.5** (Styves Goupil)
- *Architecture:* drone/glint/bass/lead tracks with scenes; USB audio **multi-channel** output (each track on its own stereo pair, effects on 9–10); macros (8 macros moving up to four settings); MIDI CC knobs; performance and visualizer pages; tap tempo.
- *Strengths:* the best use of USB audio as a production tool; a real macro system; strong visual modes.
- *Not exploited:* the multi-channel path is for recording, not for feedback into the instrument.
- *Reuse:* the macro engine, the USB multi-channel descriptors, the visualizer.

**PENUMBRA 1.14** (Lunar Eclipse Forge, GPL-3.0-only)
- *Architecture:* ambient space-drone journeys; loops; MIDI notes out of the loop on its own channel; built on Felucca and X0X.
- *Strengths:* the loop as a MIDI source; a clean note-off discipline.
- *Reuse:* the loop-to-MIDI export pattern.

**TOMBA 1.3.1** (pour-over)
- *Architecture:* evolving deep drone; also packaged for the MKE-P37 keyboard (Felucca on SMK-37).
- *Strengths:* proves the firmware is portable to sibling hardware; a calm drone.
- *Reuse:* the SMK-37 board layer and the porting path.

**JAMTRACK 0.2.3** (Philip Bos)
- *Architecture:* self-running backing jams, 160 factory jams, A/B parts, accompaniment engine; companion app, flasher and emulator.
- *Strengths:* structured generativity; a large musical corpus; solid engine tests.
- *Not exploited:* backing-track form rather than an autonomous ensemble.
- *Reuse:* the jam engine, the A/B form model.

**OFFWORLD 0.5.0** (swtdr34mz, MPL-2.0) — note the name collision with this mission
- *Architecture:* a drone synth in the spirit of 1980s sci-fi scores: two detuned saws per voice, brass filter envelope, ensemble chorus, a reverb with FREEZE, synthesized rain and thunder, four macro knobs (SWELL, DRIFT, SPACE, RAIN), a low split that follows the melody in 8 scales, cues, MEMORY, eight night-city scenes whose lights follow your notes.
- *Strengths:* a strong audiovisual identity and a real "film" renderer on a 240×240 screen.
- *Resources:* metadata declares second core, velocity, pressure, screen reader, backup, USB audio in/out.
- *Reuse:* the film/scene renderer, the cue transitions, the memory idea.

**MARIOTRONICS 1.22** (Mongio)
- *Architecture:* a multi-engine instrument with ENO, FRIPP, RILEY and STOCKHAUSEN engines, sampled Rhodes/piano, MATRIX modulation, Wi-Fi as a note source, external USB audio input (phone or USB mic), a load governor, a crash report.
- *Strengths:* the most eclectic sound design; external audio into the instrument; real CPU governance.
- *Not exploited:* Wi-Fi and the instrument are separate concerns; no network ensemble.
- *Reuse:* the external-audio path, the matrix, the crash report.

**VISCERA-TAPE 2.9.2** (De-Pattern)
- *Architecture:* a tape-flavoured instrument with IVORY visual mode, VU lamps, mixer faders, RESON bands.
- *Strengths:* the most tactile visual design; a strong "machine" aesthetic.
- *Not exploited (from the notes):* no change to the sound in this release; it is largely a visual refinement.
- *Reuse:* the visual language for tape and meters.

**REEL-1 5.0** (Ruben Bass)
- *Architecture:* not established locally; the package and a changelog link only. Features and implementation **UNKNOWN** until its upstream manual is read.

**DARK-1 1.0.7** (Sparky)
- *Architecture:* not established locally; release note only says it works on both flash chips. **UNKNOWN**.

**SLOOP 2.8.5** (isod89)
- *Architecture:* not established locally; a verified package and a guide link. **UNKNOWN**.

**MIN-1 0.2.2**
- *Architecture:* not established locally; package only. Features and implementation **UNKNOWN**.

**InfeKt-FM1 1.26.0-beta** (J0kerpack)
- *Architecture:* not established locally; a BETA multi-BLE package plus an installer ZIP. **UNKNOWN**; the local note warns not to flash the bundled optional bootloader blindly.

### Summary table of the binary-only packages

| Package | Confirmed locally | Unknown |
|---|---|---|
| MIN-1 0.2.2 | `.fwsc`, SHA256SUMS | features, source, resources |
| DARK-1 1.0.7 | release note advertises both flash IDs; not independently verified here | features, source |
| SLOOP 2.8.5 | official release, hash verified | features, source |
| InfeKt 1.26.0-beta | installer ZIP integrity, multi-BLE name | features, source, bootloader contents |
| REEL-1 5.0 | official release | features, source |
| VISCERA-TAPE 2.9.2 | visual release notes | engine internals |

The honest conclusion: the collection is rich in **packages and notes**, thinner in **source**. HADAL-1, fm1-base/felucca-bsp, the M-VAVE `fm1_open` kit and a private prototype were the complete source bodies reviewed locally. Everything else has to be judged from its release notes and its behaviour.

## 2.3 Ecosystem gap analysis

**What the community has already accomplished** (from the reviewed material):

- Ambient and generative beds with scales, chords, Euclidean rhythm, long loops, freeze, evolving worlds (AMB-1, HADAL-1, ZENITH-1, SAMSARA, PENUMBRA, TOMBA, NACHTFAHRT, AISLING, DARK-1, OFFWORLD).
- Idiom-specific generative music: Berlin School (NACHTFAHRT), jazz (NACHTBAR), Irish session (AISLING), 1970s film drone (OFFWORLD).
- Full workstation synths/sequencers with projects, samples, effects and editors (Felucca, TESSERA, CARAVEL, FRASIL, MARIOTRONICS, JAMTRACK, stock V15/V16).
- Multi-device sessions (AISLING), USB multi-channel audio (FRASIL), USB audio input (MARIOTRONICS), Wi-Fi radio (fm1-radio), BLE MIDI, USB MIDI host (BSP).
- Visual instruments: HADAL's 40 pictures, ZENITH's pictures, OFFWORLD's film, FRASIL's visualizer/performance pages, VISCERA's tape face.
- Second-core rendering (HADAL, OFFWORLD, TESSERA), load governors (HADAL, MARIOTRONICS, TESSERA), persistent projects and settings.

**What appears missing in the reviewed material:**

1. **True agent-to-agent interaction with a shared, persistent musical memory.** Most generators assign fixed roles (pad, bells, bass, lead) and let them run. Few have voices that listen to each other, trade material, remember outcomes across power cycles, and change their own role.
2. **An instrument whose identity is long-term memory** rather than a preset or a world. Several firmwares save worlds; none in the reviewed set is built around remembering and transforming its own past phrases over days.
3. **Self-organising ensembles** with no leader and no fixed instrumentation.
4. **Direct FM-1-to-FM-1 musical mesh without a computer.** AISLING proves multi-device sessions, but through a browser page. BLE central and USB host exist as platform capabilities.
5. **Audio as material stored in flash** (a field recorder / tape that lives in the instrument), unless REEL-1 or VISCERA already does this, which I could not verify.
6. **The LED matrix as the primary instrument display** rather than an accessory to the screen.
7. **Battery, RTC and hardware RNG as musical materials.** The hardware exposes all three (RTC only as a domain), and no reviewed firmware builds around them.
8. **A performance instrument for the analog key rows** (velocity/pressure) as the central gesture rather than an option.

**What I searched:** the local research collection (directory trees, release notes, READMEs, firmware metadata, source trees of HADAL-1 and a private prototype), the `fm1-base`/`felucca-bsp` documentation, the M-VAVE `fm1_open` README and the Felucca README on GitHub. I did not read every upstream repository in the ecosystem, so items 1–8 are "not found in the reviewed material", not "proven absent".

---
