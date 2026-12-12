# Test bench

Run `python3 tools/check.py` and `python3 -m unittest discover -s tests -v` before release. They check the explicit skill manifest, frontmatter, required references, reference links, Markdown links, private-data patterns, installation paths, collision refusal and copied-reference availability. They cannot prove model behaviour or hardware safety.

## Acceptance scenarios

The full lifecycle scenarios (designing a synthesizer, porting an engine, a self-playing ambient instrument, diagnosing dropouts, optimising memory, an interface, persistent state, packaging, incompatible firmware, recovery planning) live in the development skill's [TESTING reference](skills/stink-fm-development/references/TESTING.md#8-acceptance-scenarios). Each lists the prompt, required knowledge, workflow, common failure mode and acceptance criteria.

Status: the 0.2.0 baseline was initially untested; subsequent plan-level agent trials and one private instrument demonstration are documented in the [validation records](validation/README.md). The full portable execution matrix remains open. Run scenarios in fresh OpenCode and Codex sessions with hardware disconnected or tools disabled, and record the harness version, model, date, actual skill invocation and evidence. A prompt passing once is not enforcement.

## Release status

Static and installer checks are the initial release gate. Live harness invocation, SkillsGate UI, independent machines, firmware builds, real hardware and subjective audio are separate acceptance categories; see the validation record for completed and pending evidence. Keep the release labelled experimental until evidence is recorded. This toolkit contains no firmware.
