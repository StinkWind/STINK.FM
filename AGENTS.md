# STINK.FM laboratory protocol

For any FM-1 firmware, preset, tooling or hardware task:
1. Load stink-fm-foundation via your harness or read its SKILL.md. Read the full technical foundation and evidence ledger on first substantive use, then relevant sections for subsequent tasks. Read the source map and applicable engineering/safety references. If unavailable, stop technical assumptions and report the blocker.
2. Load stink-fm-development for implementation, testing and builds. Load stink-fm-device-safety for packaging, persistence, USB/device operations and recovery. Inspect existing code, licences, exact revisions, dirty trees, build docs and tests before proposing changes.
3. State scope, reference version, evidence, risks and whether device operations are approved. Reuse existing code, keep changes minimal and complete, preserve owner creative authority.
4. Host first. A build is not a hardware test; a hardware test is not a listening test. Report each separately and note skipped checks.
5. Explicit owner approval is required for any hardware write or disruptive device operation; build approval is not flash approval. Preserve bootloader, factory/user data and recovery paths.
6. Close with evidence, tests, regressions, open questions and the next safe step. Record durable discoveries in the knowledge ledger or project-local notes; never commit private hardware data. No unrelated changes or unsolicited agent launches.

These are behavioural instructions, not a sandbox or a hardware interlock. An agent can fail to follow them. Use independent permissions and physical control of the device.
