---
name: stink-fm-device-safety
description: FM-1 safety gate for device access, packaging, firmware or preset installation, persistent flash, USB/MIDI interaction, backup and recovery. Requires stink-fm-foundation.
---
# STINK.FM device safety
Load stink-fm-foundation and read its `references/DEVICE-SAFETY.md`, `FOUNDATION.md` and `KNOWLEDGE.md`. Resolve the correct upstream recovery guide and package notes through `SOURCES.md`.

No hardware write, erase, reset/download mode, recovery or disruptive MIDI/USB operation without explicit owner approval for the specific action. No unattended flashing. Preserve stock bootloader, factory voices, settings, calibration, identity and user projects. Never treat a flash map as permission to write. Bootloader changes and full restores are outside normal scope.

Before any approved write: identify the live unit and variant, firmware, bootloader, intended regions, compatible installer and recovery path. Create a fresh full backup via a verified safe method, verify exact length and hashes; preserve older known-good factory backups. Stop if the method, compatibility or identity is uncertain. Keep private dumps local. A historical backup does not establish live state.

Check firmware image/layout, loader compatibility, storage bounds, power-loss behaviour and XIP stalls. Do not assume app-only means settings-safe. Prefer upstream documented tooling and dry-run when supported; stop on errors. Verify readback/behaviour as appropriate and record results without sensitive identifiers. Recovery needs separate approval.

## Recovery
For classification, pre-flight gate, restore routes and the never-do list, read [RECOVERY.md](references/RECOVERY.md). It is a planning aid, not a substitute for the upstream recovery tool's own instructions.

If a required document or tool is unavailable, report the blocker and stop. Do not improvise a flash map or a recovery procedure.
