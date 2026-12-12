# Recovery planning

Recovery is a destructive-capable operation. Read the exact upstream recovery README and the foundation's `references/DEVICE-SAFETY.md` first. Every step below needs explicit owner approval for that specific action. Never run a recovery command "to see what happens".

## 1. Classify the situation

| State | Symptom | Likely route |
|---|---|---|
| A. Running | Normal boot | No recovery. Back up before any change. |
| B. Software-bricked | Black screen, but USB shows a disk `WL82 UBOOT1.00` (VID:PID `4C4A:8057`) | Chip ROM boot is reachable: app-only restore or full restore |
| C. Firmware won't start | Unit boots but the app crashes or shows safe mode | Installer may still reach it; try another firmware |
| D. Settings corrupted | Boots, but presets/songs are wrong after switching firmware | Stock reset, then settings repair |
| E. No USB at all | Nothing appears on USB in any mode | Hardware route (Transporter) or expert diagnosis |

The mask-ROM `WL82 UBOOT1.00` mode cannot be erased by an update. A black screen alone does not prove the unit is in it: check USB (`lsusb`, `lsscsi`, Device Manager, `dmesg`).

## 2. Getting into ROM boot

Try in order, with a data cable directly into the computer (no hub):

1. The recovery tool's soft key from a unit that still answers (writes nothing; a power cycle brings it back).
2. Hold OCT− and OCT+ while switching on, for several seconds.
3. Wait two full minutes: a watchdog and a boot-loop guard may enter ROM boot after repeated failed boots.
4. Three quick restarts.
5. Hold OCT−, OCT+ and HOME for ~5 s, then power on with OCT− (varies by firmware).

If none works and nothing with vendor ID `4C4A` ever appears, the chip is not reaching ROM boot over USB. Do not keep guessing.

## 3. Pre-flight gate (before any write)

- Identify the physical unit, flash variant (`0x856014` or `0xB36014`), installed firmware and bootloader.
- Take a **fresh full 1 MiB backup** twice, compare the reads, store the SHA-256. Preserve the historical factory backup separately.
- Confirm the exact package identity and target range. Read the upstream compatibility notes.
- Confirm the recovery route for that variant and the power/USB stability.
- Stop on any mismatch, torn read, blank image or unsupported loader.

A verified hash proves integrity, not recoverability. A historical backup does not establish the live state.

## 4. Restore routes

- **App-only restore** (`0x4000–0x92FFF`): for a working boot head. Stock V15 is the safe package; a V16 package runs past that range and is refused by the legacy route. Never write a `.fwsc` itself: extract the firmware region first with the tool.
- **Full restore**: rewrites every differing 4 KiB sector, **boot head included**, with its own checks. Only for a damaged/replaced boot head or a deliberate full-image restore. It requires valid JieLi headers and the stock head (or an explicit override). It preserves unit-specific Bluetooth data and `key_mac` unless asked otherwise.
- **Settings repair**: puts stock settings sectors back to factory state from a factory dump. It deletes songs/sounds/settings in those areas; the backup keeps them.
- **M-Flasher**: the normal firmware installer for a running unit. Read its safety documentation (`docs/safety.md` upstream).
- **Transporter**: a hardware bridge (Seeed XIAO RP2040) when USB never enumerates. It cannot write the boot head.

## 5. After a write

- Read back and compare; the tool should verify every byte.
- If verification fails: **do not power off**. Re-run the same restore with a better cable/port.
- Unplug, switch off, wait ~5 s, switch on.
- Test boot, sound, keys, USB MIDI, settings. Record results (no unit identifiers).

## 6. Never

- `erasechip`, or any whole-chip erase.
- Write the boot head as a routine step.
- Share, substitute or blindly write back a full flash image from another unit.
- Use a factory region, Bluetooth sector or `key_mac` as scratch space.
- Downgrade V16 to V15 blindly.
- Assume an app-only write leaves settings untouched.

## 7. If it still fails

Stop, keep the unit powered as instructed by the tool, preserve the logs and the backup folder, and report: unit state, flash ID, package identity, exact command, verification result, and what was written. Do not improvise a new flash map.
