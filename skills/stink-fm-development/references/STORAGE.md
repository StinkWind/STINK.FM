# Persistent storage and preset architecture

Read the foundation's `references/DEVICE-SAFETY.md` before writing anything to flash. Storage is a device-side change even when it is "just a save".

## The store model (Felucca storage, exposed by fm1-base)

- An app declares an object enum ending in `OBJ_NOBJ` and an `APP_STORE_MAP` of flash offsets. `OBJ_PANEL` is the platform's calibration object; do not use it for your data.
- Each object has **A/B copies** plus a record with its number, length and CRC. The upstream A/B + CRC design aims to retain a valid prior object on a torn write. Verify the selected implementation and failure cases; this is not a guarantee for arbitrary power cuts or multi-object transactions.
- `PLAT_STORE_MAX` is **3840 bytes per object** in the inspected `plat.h`. A larger preset must be split across objects or stored in the data area with your own format.
- API: `plat_store_save(obj, src, len)` (0 = ok, -8 = pool full), `plat_store_load(obj, dst, max)`, `plat_store_head`, `plat_store_size`, `plat_store_room` (pooled objects).
- An object's number is stored in its record, so keep the numbering stable across releases.
- Pooled objects (`APP_STORE_POOL`, `_BASE`, `_N`, `_OBJ0`, `_OBJN`, `_OLD`) share sectors instead of owning a pair each. Multi-object consistency is still your design: a save of N objects that finds N keeps every previous copy, but you must handle an interrupted multi-object update.

## Flash regions an app may use

| Window | Range | Notes |
|---|---|---|
| Main store | `0x97000–0xDFFFF` | The platform's data area; store objects live at the offsets you gave them. Keep to the rest. |
| XDATA0 | `0x93000–0x96FFF` | Overlaps the stock settings sector. |
| XDATA1 | `0xE7000–0xFBFFF` inclusive per BSP (`0xE5000` start per `plat.h`) | Overlaps Bluetooth data and factory voices; see the discrepancy in DEVICE-SAFETY. |

API for big data: `plat_data(off)`, `plat_data_erase(off)` (a 4 KiB sector), `plat_data_write(off, src, n)`, `plat_data_read(off, dst, n)`. Main loop only. An erase or write stops everything for a moment, **including audio** (no flash reads meanwhile).

The update loader clears an update record it finds at the end of a sector in the XDATA windows: keep bytes `0xF00–0xF07` of each sector erased, or make sure they never read as a record. See the platform header for the exact pattern.

## Wear and power loss

- NOR flash has a finite erase-cycle life. A/B copies double the writes. Keep saves rare (on user action, on idle, or every several minutes), not every frame.
- A journal in a ring of sectors spreads wear. Do not assume a flat 128 KiB journal exists; a 3840-byte object model with A/B records has its own arithmetic.
- Assume power can fail mid-write. Exercise the A/B CRC design with a host `reboot` test and `flash_fail` (all saves return failure). This does not simulate partial sector programming or physical power loss. Use a dedicated torn-write model for those claims; actual hardware tests require separately approved disposable state.
- Never store high-frequency state (every note) directly; keep it in RAM and persist a summary.

## Preset architecture

A robust pattern:

```
struct preset_hdr {
  uint32_t magic, version, length, crc;
  uint8_t  name[16];
};
```

- Version every format and write a migration function; never break old saves silently.
- Keep one object per user preset, or a packed bank with a directory and per-entry CRCs.
- Separate "factory" content (in the image) from user content (in the store).
- Expose a backup/restore over USB (`backup = true`, `APP_BACKUP_OBJS`, magic, version, "what replaces") so a user can keep their work. Exclude the panel calibration.
- A restored object set must reload every subsystem; define `app_backup_restored()`.

## Capacity arithmetic

Nominal store `0x97000–0xDFFFF` = 299,008 B = 292 KiB. At 44.1 kHz 16-bit mono that is ~3.39 s of raw audio; stereo halves it. Metadata, A/B copies, live objects and existing projects reduce it. Do not quote the nominal number as usable payload.

## Pitfalls

- Saving from the audio interrupt or the 1 kHz tick.
- Erasing a sector that holds another object.
- Using factory regions, Bluetooth data or `key_mac` as scratch space.
- Writing a 4096-byte object (the cap is 3840 in the inspected revision).
- Assuming a successful `save` is durable before a flush or power-cycle test.
- Assuming app-only installation leaves settings untouched; community runtime storage can overlap stock settings.
