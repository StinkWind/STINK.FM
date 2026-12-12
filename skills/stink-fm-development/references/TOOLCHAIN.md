# Toolchain and builds

How a source tree becomes a host binary, a browser emulator and an installable `.fwsc`. Commands are from the
reviewed fm1-base/HADAL material; always inspect the selected project's `BUILDING.md` first.

## Prerequisites

| Need | Detail |
|---|---|
| Python 3 | Build and packaging scripts |
| JieLi pi32v2 toolchain | clang 4.0.1; Linux x86-64. On other hosts use the project's documented container/emulation |
| AC79 SDK | The JieLi AC79 SDK checkout. Even a radio-free package needs three SDK files (`uboot.boot`, `cfg_tool.bin`, `eq_cfg_hw.bin`) |
| Emscripten | Optional, for the browser emulator |
| Node.js | Optional, for browser/JS tests |
| `mido` + `python-rtmidi` | Only for installing over USB from the command line |
| Pillow | Font generation on some projects |

The pinned build tool supports `JIELI_TOOLCHAIN`, `AC79_SDK` and `--sdk`. Check wrappers for additional environment overrides; do not assume a generic parallel-job variable.

## Commands (fm1-base family)

```sh
# from the app directory (the one with fm1.toml)
../base/tools/build.py .            # native firmware package
../base/tools/build.py . --host     # host simulator binary
../base/tools/build.py . --web      # browser emulator (Emscripten)
../base/tools/build.py . --no-ble   # same firmware without Bluetooth
../base/tools/build.py . --release 1.0   # release identity/version
../base/tools/build.py . --rfm1     # .rfm1 for host apps
```

HADAL's wrapper is `./build.sh` with `--host`, `--web`, `--release X.Y` and a default native build. A project's
script is a convenience, not a generic command; read it.

## fm1.toml

The build configuration. Common keys (check the selected revision for the full set):

```toml
name = "MYAPP"              # APP_NAME comes from app.h; this names build files
id_prefix = "FM-1_11"        # example only: choose a non-conflicting prefix
usb_manufacturer = "..."
usb_product = "..."
ble = true                  # Bluetooth MIDI
ble_central = true          # FM-1 connects to BLE MIDI devices too
usb_audio_in = true         # USB audio recording
usb_audio_out = false       # computer audio through the FM-1
cpu2 = true                 # second core
cpu2_fallback = true        # one core after a failure instead of a restart
words = "words.tsv"         # UI strings and screen-reader words
include = ["dsp"]
o2 = ["dsp/engine.c"]       # files compiled at -O2
tagline = "..."
repo = "https://..."
licence = "MPL-2.0"
credits = "..."
```

Other options seen in fm1-base docs: `wifi`, `ble_stack = "own"`, `ble_pairing`, `bt_audio`, `mirror`, `backup`,
`msc`, `usb_host`, `resources`, `font_full`, `net`.

## Outputs

| Build | Output |
|---|---|
| Native | `build/NAME.bin`, `build/loader/ota.bin`, `build/NAME.fwsc` |
| Host | `build/host/NAME_host` (+ script drivers) |
| Web | `build/emu/` (HTML/WASM) |
| rfm1 | `build/rfm1/ID-VERSION.rfm1` |

Release builds may require author/credits and other metadata; inspect the pinned build tool’s requirements. Do not use an existing instrument identity for a new public release.

A `.fwsc` is a package: boot head, app image, update loader, descriptors. The app slot is `0x8DFBC` bytes in the
reviewed packager. Do not hand-edit a package; rebuild it.

## Install

Installing is a **device operation**. Load stink-fm-device-safety and get explicit owner approval first.

```sh
python3 base/tools/fm1_install.py build/NAME.fwsc     # USB-MIDI installer
python3 base/tools/fm1_install.py --info              # identify the connected FM-1
```

There are also web installers (Chrome/Edge with WebMIDI) and M-VAVE's M-UPGRADE. Installing a firmware is not the
same as building one.

## Reproducibility

Record: the app commit and every submodule commit, toolchain path and version/hash, SDK revision, `fm1.toml`,
build command, and output SHA-256. A dirty tree must be reported, not hidden. Build artifacts are not installs.

## Common failures

| Symptom | Likely cause |
|---|---|
| Missing `uboot.boot` / `cfg_tool.bin` | `AC79_SDK` unset or wrong revision |
| Toolchain not found | `JIELI_TOOLCHAIN` unset; or you are not on Linux x86-64 and skipped the container |
| `double` linked | Floating-point or libm use; use fixed point |
| Image/RAM/pool overflow | Too many buffers or voices; see the map file |
| Submodule missing | Clone with `--recursive` or `git submodule update --init --recursive` |
| Font generation fails | Pillow/raqm missing; use the project's documented fallback |
| Package rejected on install | Wrong identity, wrong flash variant support, or incompatible lineage |

## Related references

- [DSP.md](DSP.md) for the audio architecture.
- [TESTING.md](TESTING.md) for the host and browser test workflow.
- The foundation skill's `references/SOURCES.md` for upstreams.
