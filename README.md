# STINK.FM

![STINK.FM — Engineering reference & operating instructions](manual/cover.svg)

**Digital Sound Development System · FM-1 Series**

Technical publication ST-FM1 / Draft revision 1.00

*The art and engineering of FM-1 firmware.*

Independent, model-agnostic agent skills and an engineering reference library for the M-VAVE FM-1. Not a synthesizer firmware, flasher, vendor service manual or affiliated product.

## 00 — Before operating this unit

The FM-1 is a remarkable little machine. This publication exists so that developers and their agents can spend less time rediscovering its architecture and more time inventing instruments.

**Do not erase, flash, reset into download mode, replace a bootloader or attempt recovery without specific owner authorization.** Consult the [device safety reference](skills/stink-fm-foundation/references/DEVICE-SAFETY.md) and the exact upstream tool documentation. A diagram is not permission to write.

## 01 — Quick installation

See [installation instructions](INSTALL.md) for requirements, supported harnesses, copy mode and collision checks. From a local clone:

```sh
python3 tools/install.py --dry-run
python3 tools/install.py
```

| Skill module | Function |
|---|---|
| [stink-fm-foundation](skills/stink-fm-foundation/SKILL.md) | Hardware, evidence, source map, engineering protocol |
| [stink-fm-development](skills/stink-fm-development/SKILL.md) | DSP, generative design, interface, toolchain, tests |
| [stink-fm-device-safety](skills/stink-fm-device-safety/SKILL.md) | Compatibility, backups, installation planning, recovery |

Start a fresh agent session. Load the foundation first and merge the [project protocol](AGENTS.md) into your existing instructions. Native discovery is not a guarantee of compliance.

## 02 — Engineering reference

| Chapter | Subject |
|---|---|
| 00 | [Before operating this unit](skills/stink-fm-foundation/references/DEVICE-SAFETY.md) |
| 01 | [General description](skills/stink-fm-foundation/references/FOUNDATION.md) |
| 02 | [System configuration and hardware](skills/stink-fm-foundation/references/HARDWARE.md) · [connectivity](skills/stink-fm-development/references/CONNECTIVITY.md) |
| 03 | [Theory of operation and engineering](skills/stink-fm-foundation/references/ENGINEERING.md) · [storage](skills/stink-fm-development/references/STORAGE.md) |
| 04 | [Digital signal processing](skills/stink-fm-development/references/DSP.md) |
| 05 | [Generative composition](skills/stink-fm-development/references/GENERATIVE.md) · [reference-audio method](skills/stink-fm-development/references/AUDIO-INFORMED.md) |
| 06 | [Development procedures](skills/stink-fm-development/references/TOOLCHAIN.md) · [interface](skills/stink-fm-development/references/INTERFACE.md) |
| 07 | [Installation](INSTALL.md) · [servicing and recovery](skills/stink-fm-device-safety/references/RECOVERY.md) |
| 08 | [Testing and troubleshooting](skills/stink-fm-development/references/TESTING.md) |
| 09 | [Technical specifications and evidence ledger](skills/stink-fm-foundation/references/KNOWLEDGE.md) |
| 10 | [Research & development records](research/README.md) · [validation records](validation/README.md) |

The chapters point to the same canonical references used by the skills. No duplicated manual needs synchronising.

## 03 — Demonstration recordings

[MOMENTS LOST — THE LAST RAIN](showcase/README.md) is the first physical artistic demonstration of the workflow. An autonomous cinematic composition synthesized live on the physical instrument; the separate demonstration MP3 is a host-simulator render. This toolkit does not include its firmware or the reference soundtrack.

## 04 — Publication status

**Experimental v0.2.0 baseline; v1.0 documentation draft.** See [validation records](validation/README.md), [test bench](TESTING.md) and [change history](CHANGELOG.md). One successful instrument is not certification of every skill, model or hardware revision. The full acceptance matrix and independent release review remain open.

## 05 — Acknowledgements

[CREDITS](CREDITS.md) · [upstream source map](skills/stink-fm-foundation/references/SOURCES.md) · [contributing](CONTRIBUTING.md) · [MIT licence](LICENSE)

STINKWIND / 2026. Please retain this manual for future reference.

*Your agent has read the fucking manual.*
