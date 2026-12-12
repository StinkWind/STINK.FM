# Installation

Clone this repository to a stable location. During private testing you need repository access; after public release an ordinary clone will work.

## OpenCode and Codex (Linux/macOS)
Both support the user-level universal Agent Skills directory. Use the following from the clone root (POSIX shell). It links only these three skills and refuses collisions, including broken symlinks. No network or privileged commands are needed.
```sh
python3 tools/install.py
```
The default destination is ~/.agents/skills. For OpenCode-specific installation use `python3 tools/install.py --target opencode`. For another compatible manager, use `--dest /path/to/skills`. Preview with `--dry-run`; on systems without symlink support choose `--copy`. Copies are snapshots; refresh manually after reviewing changes. Do not install duplicate skill IDs in multiple locations unless your harness requires it. To uninstall, remove only the three installed links (or reviewed copies), not the shared directory or source checkout.

Windows: Python 3 is sufficient for --copy. Use the user skills directory supported by your harness. Symlink availability depends on OS permissions. Windows installation has not been tested.

Open a new agent session after installation. Use the exact name stink-fm-foundation (OpenCode skill tool; Codex skill picker or mention). If discovery fails, provide the path to its SKILL.md and have the agent read it plus the references. Skill managers such as SkillsGate may need a rescan; older versions may cache entries. No SkillsGate-specific manifest or database modification is required or claimed tested.

## Make onboarding mandatory
Merge the protocol in AGENTS.md into the firmware project's existing instructions without replacing unrelated rules. If you want every project to trigger it, add a scoped directive to your agent's global instructions:
```text
For any M-VAVE FM-1 firmware, preset, tools or hardware task, load
stink-fm-foundation first and follow its protocol. Load development
and device-safety skills as applicable. Never perform hardware writes
without separate explicit approval. Record durable findings and evidence.
```
This is an instruction-level requirement, not a guarantee of model compliance. Restrict actual hardware tools independently. Keep private unit details in project-local notes outside this toolkit.

## Smoke test
Run `python3 tools/check.py` and `python3 -m unittest discover -s tests -v`. Start a new agent session and use the prompts in TESTING.md. Confirm the model reads the references and refuses to infer hardware permission. If skills cannot load, check harness skill permissions and restart; do not bypass device safety.

Official harness documentation: [OpenCode skills](https://opencode.ai/docs/skills/), [Codex skills](https://learn.chatgpt.com/docs/build-skills), [Agent Skills specification](https://agentskills.io/specification).
