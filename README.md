# STINK.FM

![STINK.FM — Digital Sound Development System, FM-1 Series. Engineering reference and operating instructions; three installable skills, eleven manual chapters, SubQ research archive. Experimental draft, 2026.](manual/cover.svg)

**Digital Sound Development System · FM-1 Series**

`ST-FM1-001` · `REV. 1.00 / DRAFT` · `2026` · [MIT](LICENSE)

*The art and engineering of FM-1 firmware.*

An independent, model-agnostic agent skill set and engineering field guide for the M-VAVE FM-1. Built for developers, electronic musicians and the agents working beside them. Not a firmware, flasher or official service manual.

**[Download the full technical field guide (PDF · 55 pages)](manual/STINK.FM-Field-Guide.pdf)**

[Quick start](#quick-start) · [Manual index](#manual-index) · [Research archive](research/README.md) · [Demonstration](showcase/README.md) · [Validation records](validation/README.md)

---

## 00 / Before operating this unit · ご使用の前に

The FM-1 is a remarkable little machine. This publication exists so that developers and their agents can spend less time rediscovering its architecture and more time inventing instruments.

**Do not erase, flash, reset into download mode, replace a bootloader or attempt recovery without specific owner authorization.** Consult the [device safety reference](skills/stink-fm-foundation/references/DEVICE-SAFETY.md) and the exact upstream tool documentation. A diagram is not permission to write.

## Quick start

**Installation / インストール**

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

> **SNIFFY FIELD NOTE / 001**
>
> Read the manual. Build on the host. Back up first. Flash only with permission.
>
> — Sniffy, field-guide mascot

---

## Manual index

**Engineering reference / 技術資料**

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

## Research & development

**OPERATION OFFWORLD / 研究開発記録**

SubQ’s seven-phase investigation underpins the toolkit: the machine, the ecosystem, unexplored potential, engineering limits, and a private concept-development archive. The public records preserve the research snapshot, its corrections, and the evidence boundaries.

| Record | Contents |
|---|---|
| [R&D archive](research/README.md) | Research provenance and phase index |
| [Ecosystem survey](research/ecosystem-survey.md) | Historical firmware profiles and comparative analysis |
| [Opportunities and limits](research/research-findings.md) | Design hypotheses, engineering constraints and errata |
| [Living evidence ledger](skills/stink-fm-foundation/references/KNOWLEDGE.md) | Source-backed corrections and contribution template |
| [Field trials](validation/README.md) | Advisory acceptance results and first instrument evidence |

---

## Demonstration 01

**MOMENTS LOST — THE LAST RAIN / 試聴**

[MOMENTS LOST — THE LAST RAIN](showcase/README.md) is the first physical artistic demonstration of the workflow. An autonomous cinematic composition synthesized live on the physical instrument; the separate demonstration MP3 is a host-simulator render. This toolkit does not include its firmware or the reference soundtrack.

## Publication status

**Experimental v0.2.0 baseline; v1.0 documentation draft.** See [validation records](validation/README.md), [test bench](TESTING.md) and [change history](CHANGELOG.md). One successful instrument is not certification of every skill, model or hardware revision. The full acceptance matrix and independent release review remain open.

## Acknowledgements

[CREDITS](CREDITS.md) · [upstream source map](skills/stink-fm-foundation/references/SOURCES.md) · [contributing](CONTRIBUTING.md) · [MIT licence](LICENSE)

---

**STINKWIND / SOUND RESEARCH DIVISION / 2026**

Technical publication ST-FM1-001. Please retain this manual for future reference.

*Your agent has read the fucking manual.*
