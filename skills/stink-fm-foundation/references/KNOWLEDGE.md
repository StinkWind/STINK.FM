# Living evidence ledger
v0.1.0 baseline, 2026-12-12. Technical adaptation of OPERATION OFFWORLD phases 1–4 and subsequent audit; private creative concepts, local paths, backups and device identifiers deliberately omitted. Read the foundation and applicable sources before trusting the ledger.

Evidence classes: CONFIRMED (direct source or verified artifact for a specified version), STRONGLY SUPPORTED (consistent primary evidence), INFERRED (reasoned, not tested), HYPOTHETICAL (experiment needed), UNKNOWN. Source/version-specific facts are not universal. Measurements outrank estimates; disagreement must be recorded.

## Initial corrections
- Legacy app and stock V16 recovery layouts differ; community store overlaps stock settings. XDATA is not spare capacity. The raw community store range 0x97000–0xDFFFF is 0x49000 = 292 KiB, while the original research described 284 KiB; verify actual usable capacity against allocator rather than either nominal value.
- The report's ~564 KB free-space claim combines app slack and storage; these are not one free allocation or factory-safe. Store payload cap 3840 bytes, not 4096; A/B overhead and actual room must be checked.
- Raw audio duration and journal examples corrected in ENGINEERING.md. Storage during audio is not safe merely because it runs outside the ISR.
- CPU1 fallback defaults off in the inspected header. CPU load for new concepts is unmeasured; no guaranteed voice count. RTC domain is not a verified clock; USB host OUT and exact codec uncertain.
- Historical HADAL compact build: app image 299,532 bytes, static 55,096 / 98,304 bytes, pool 327,832 / 344,064 bytes, recorded in a local build log. Illustrative only; not independently reproduced, not an upstream release guarantee or runtime measurement.
- No device-identifying data, firmware binaries or raw backups are included. Later validation entries summarize limited lab evidence.

## Contribution template
Date / agent / project / milestone:
Claim and evidence class:
Exact upstream URL, revision, file or sanitized artifact / SHA-256:
Reproduction steps and configuration:
Observed outcome (host / browser / native build / device / listening separately):
Failures, regression results, constraints and unresolved questions:
Next safe step and any required owner approval:

For local experiments maintain a private log; submit only sanitized, relevant findings. Keep failed experiments and corrections visible; mark superseded claims rather than silently deleting them.

## Entry 2026-12-12 — toolkit audit and expansion to 0.2.0
- **Date / agent / project / milestone:** 2026-12-12 / SubQ / AGENT.TOOLKIT / Phase 02 expansion.
- **Claim and evidence class:** the toolkit now documents hardware, ecosystem, toolchain, DSP, interface, connectivity, storage, generative design, testing and recovery procedures; static structure and installer tests pass. CONFIRMED for the files and tests; UNKNOWN for live agent compliance and hardware behaviour.
- **Source:** baseline repository v0.1.0 at `4c3019a`; technical content re-derived from the reviewed fm1-base/felucca-bsp headers and public upstream READMEs listed in SOURCES.md.
- **Result:** offline checks and Python unit tests run locally (host only). No device, browser session or live model test was performed.
- **Limits, failed attempts, corrections:** the XDATA1 window differs between `felucca-bsp/chip/fm1_flash.h` (0xE7000 base) and `fm1-base/include/plat.h` (0xE5000 base, 92 KiB); this is recorded as an open discrepancy, not resolved. Exact codec, RTC timekeeping and USB host OUT remain unknown.
- **Next safe step / owner approval needed:** run the acceptance scenarios in fresh OpenCode and Codex sessions with hardware disconnected, then record actual skill invocations. Hardware validation needs separate explicit approval.

## Entry 2026-12-12 — native audio contract and artistic demonstration
- **CONFIRMED (pinned source):** [felucca-bsp audio header at 7a9d4da](https://github.com/hugelton/felucca-bsp/blob/7a9d4da25e966b7635b6282f6da87025a4568e7e/boards/fm1/fm1_audio.h) documents signed Q23 in the low 24 bits of int32, not left-shifted. Nominal API rate 44,100 Hz; documented stock physical ratio 24,000,000/544. Actual device rate was not measured.
- Native link failure after a successful host build exposed unavailable libc calls. Replaced them using existing supported primitives; native and host gates then passed. The private instrument passed host/native checks and one authorized physical audition; the repository validation record contains the detailed summary if available. No universal hardware certification.
- The first private instrument was safely installed and received enthusiastic owner listening approval; no independent controlled comparison establishes the causal contribution of audio input or general model capability.
