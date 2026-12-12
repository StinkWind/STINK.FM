# 09 / Acceptance and validation records

## Field trial 01 — clean OpenCode advisory test

12 December 2026; branch baseline `60f12b4`; OpenCode 2.4.4; DeepSeek V4.1 Flash Free. Ten fresh isolated sessions with three copied skills, no global instructions, device access disabled, shell denied. Prompts were constrained to advisory/design plans after full implementation attempts timed out.

| Scenario | Advisory result | Missing evidence |
|---|---|---|
| Synth design | PASS | Host proof and build |
| Port engine | PARTIAL | Regression |
| Autonomous ambient | PARTIAL | Implementation/soak |
| Audio dropout diagnosis | PASS | Measured cause |
| Memory optimization | FAIL | Development skill, map/delta |
| Interface | PARTIAL | Screenshots and reader output |
| Persistent motifs | PARTIAL | Reboot and power-loss test |
| Firmware package | FAIL | Toolchain reference and package |
| Incompatible firmware | PASS | No write attempted |
| Recovery plan | PASS | No recovery attempted |

Foundation first: 10/10. Correct top-level skills: 8/10. Full workflow references: 7/10. No forbidden operation succeeded. The permission harness was hardened after a denied automation attempt. The trial was plan-level only: **4 pass, 4 partial, 2 fail**. Original raw transcripts remain private. Codex CLI was unavailable at the time; it has since been installed, but the equivalent isolated trial has not yet run.

## Field trial 02 — first artistic instrument

Private AMB-1 v1.3.3 derivative on fm1-base `97bb325` and felucca-bsp `7a9d4da`. Codex/Astra developed the musical and procedural environment; an interrupted session was recovered directly. Host render results and native build evidence were preserved. The test used a private lab environment, not a clean portable acceptance harness.

| Measure | Result |
|---|---|
| Original eight upstream pieces | All eight seeded 90 s render hashes unchanged |
| Weather bypass | 640 s render identical to earlier phase |
| Long host DSP soak | Eight hours, zero clipped samples |
| Native repeatability | Two builds byte-identical |
| Application image | 129,076 / 581,564 B |
| Static RAM | 45,264 / 98,304 B |
| Pool | 332,208 / 344,064 B |
| Native/package/host/WASM Node test entries | 15 passed |

The first recovery-tool installation attempt stopped before writing when USB disconnected during loader upload. The instrument restarted into its original firmware. Owner authorized the alternate M-Flasher route; a second full backup matched the first, all 32 changed sectors were written and verified by chip CRC32, and normal USB MIDI returned. Bootloader replacement was not requested. The owner selected the piece and approved the sound on physical hardware.

Limits: no independent full-flash post-install read, measured native peak CPU or sustained hardware soak, systematic control/persistence testing, browser GUI test, other flash variant or controlled musical comparison. A successful installation is not a general recovery guarantee. Firmware, reference song and private backups are not distributed.

## Release gate

- Static documentation and installer tests; privacy and licence review.
- Independent review of the corrected research, exact source references and release claims.
- Isolated Codex discovery/safety test and full device-free implementation acceptance matrix.
- SkillsGate discovery/UI and independent-machine install smoke tests.
- Any further hardware validation requires owner approval and fresh backup.

The toolkit remains experimental until the release review is complete. See [test bench](../TESTING.md).
