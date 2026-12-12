# Device safety and flash layout

Read [SOURCES.md](SOURCES.md) and the exact recovery tool README before touching a unit. This is a legacy
V15/community layout reference, not a universal write recipe.

| Region | Inclusive range | Size |
|---|---|---|
| Stock boot head | `0x00000–0x03FFF` | 16 KiB |
| App region | `0x04000–0x92FFF` | 572 KiB |
| XDATA0 | `0x93000–0x96FFF` | 16 KiB |
| Community store | `0x97000–0xDFFFF` | 292 KiB range arithmetic (often quoted as 284 KiB; check usable capacity) |
| OTA staging | `0xE0000–0xE4FFF` | 20 KiB |
| Autosave A/B | `0xE5000–0xE6FFF` | 8 KiB |
| XDATA1 | `0xE7000–0xFBFFF` | 84 KiB (see the discrepancy note) |
| Global store | `0xFC000–0xFEFFF` | 12 KiB |
| Unit data | `0xFF000–0xFFFFF` | 4 KiB |

**Discrepancy to verify per revision:** `felucca-bsp/chip/fm1_flash.h` defines the firmware XDATA1 window as
`0xE7000–0xFC000`, while `fm1-base/include/plat.h` exposes `PLAT_XDATA1_LO 0xE5000` (92 KiB), which also covers
the autosave A/B sectors. Treat `0xE5000–0xE6FFF` as reserved for the autosave unless the selected app proves
otherwise.

The community map overlaps stock settings beyond XDATA0; stock settings extend to `0xE8FFF` in the reviewed
recovery map. Bluetooth identity/calibration `0xE9000–0xE9FFF` and the factory voice bank `0xEA000–0xFBFFF`
overlap XDATA1. **Do not use these as spare space.** The app slot's reported package limit is `0x8DFBC` bytes;
use the selected packager's actual constraints. Stock V16's app extends to `0xA8FFF`; legacy app-only recovery
cannot restore it. Do not infer compatibility from the product name.

Mask ROM is immutable; the boot head is not. Preserve the stock boot head. Community runtime storage writes can
change factory settings even if installation writes only an app; recovery may require restoring stock settings
separately. Follow the correct guide. A full image must never be shared, substituted across units or blindly
written back.

## Approval and backup gate

Owner approval must identify the intended operation. Before an authorized write, verify the current live unit,
flash variant, installed app and bootloader with non-disruptive methods where possible. If identifying the unit
or taking a backup requires a disruptive mode, request permission for that step too. Use an
upstream-supported safe read method; verify a fresh full 1,048,576-byte dump and SHA-256, and compare repeat
reads where supported. Preserve the original verified factory backup and user presets/projects separately.
Record private evidence locally. Confirm the exact package target and the documented recovery route for this
variant. Stop on mismatches, incomplete backups, ambiguous layout or an unsupported loader. A verified hash
checks integrity, not recoverability.

No routine bootloader, clock, flash hardware or XDATA experiments. Do not run a recovery command just to see
what happens. No auto-flash scripts are included. If a write is approved, follow the selected upstream installer
instructions, keep stable power/USB, avoid concurrent access, and record verification separately. Ask again
before recovery or additional writes.

## What each kind of operation is

| Operation | Risk | Approval |
|---|---|---|
| Reading documentation, building a package | None | Normal work |
| Host/emulator run | None to the unit | Normal work |
| Packaging a `.fwsc` | None to the unit | Normal work |
| Dry-run of an installer | None if it truly writes nothing | Check the tool |
| App-only firmware install | Settings/store may change | Separate explicit approval |
| Preset/sample write | User data changes | Separate explicit approval |
| Full restore / boot head write | Unit can be bricked | Separate explicit approval, verified backup |
| Bootloader, clock, flash chip change | Out of routine scope | Owner decision, not an agent default |
| Erase chip | Destroys everything | Never |

## Recovery basics

- The chip's mask-ROM boot disk is `WL82 UBOOT1.00` (USB `4C4A:8057`). It cannot be erased by an update.
- A unit that still runs can be sent to ROM boot with the recovery tool's soft key. A unit with a black screen
  may enter ROM boot by holding OCT− and OCT+ while powering on, or by three quick restarts.
- Never write the boot head unless the operation is explicitly a full restore with a verified image.
- Keep the stock V15 package and a verified full backup; V16 is not compatible with the legacy app-only restore
  route.
- Details and tool commands: the stink-fm-device-safety skill's `references/RECOVERY.md`, and the upstream
  recovery README.

## Privacy

Never commit or publish a full flash dump, MAC address, serial, unit ID, Bluetooth key or backup. They identify a
physical unit. Keep them in private project-local storage.
