# Connectivity: USB, MIDI, Bluetooth and WiFi

The FM-1 can be a MIDI device, a USB audio device, a MIDI host, a disk, a Bluetooth peripheral/central and a WiFi station. A build gets only what its configuration asks for. Read the foundation's `references/HARDWARE.md` for the physical ports.

## MIDI

- Ports: `PORT_USB`, `PORT_BLE`, `PORT_TRS`. The TRS jack is **input only**; MIDI out goes over USB or Bluetooth.
- Packets are 4-byte USB-MIDI events: `plat_midi_in(&pkt, &port)` and `plat_midi_send(pkt, to)`. `TO_USB`, `TO_BLE`, `TO_BLE_HOST`, `TO_BLE_DEV`.
- `plat_midi_out_room(to)` reports queue space (use it to reserve note-off room), `plat_midi_out_link()` changes on each new USB connection, `plat_midi_in_from()` says where the last message came from (for thru).
- Real-time clock/transport and SysEx are supported by the platform. App-specific SysEx can be handled with `APP_SYSEX`; `plat_sysex_send` answers.
- MIDI thru with nothing echoed back: `plat_midi_send(pkt, (TO_USB | TO_BLE) & ~plat_midi_in_from())`.

## USB audio (UAC)

- Input (the FM-1 recorded by a computer) is on unless disabled; output (a computer playing through the FM-1) needs the input too.
- The default recording tap precedes computer-playback mixing. With APP_USB_ROUTE enabled, the app can instead process computer playback and include that processed signal in its recorded render. Verify the chosen capture hook.
- Multi-channel output is possible: a firmware can expose several stereo pairs (for example one per track) for a DAW.
- 44.1 kHz is the natural rate. 48 kHz needs the resampler filter, which is not in the reviewed fm1-base yet.
- `plat_usb_audio_full(1)`: the USB audio input at full level, MASTER only for the speaker/headphones. `plat_usb_play_gain(q12)` sets the computer audio's level.
- USB MIDI can sit after the audio interfaces so macOS shows the audio device. Check the descriptors in the selected revision.

## USB host (experimental)

Opt-in (`usb_host = true`): the FM-1 hosts a USB-MIDI controller or synth, directly or behind **one powered hub**. The FM-1 does not supply VBUS. Boot is always a device; `plat_usb_host(on)` switches. While hosting there is no computer, USB audio, backup or mirror. Input is reported working on hardware; the OUT path and this port still need validation. `plat_usb_lost()` tells you to release held notes when a session ends.

## Disk mode (MSC)

With `msc = true`, an app can show the computer a USB drive made of the app's own 512-byte blocks (`plat_disk_mode`, `plat_disk_poll`, `plat_disk_idle_ms`). While mounted there is no USB MIDI or audio. This is different from the mask-ROM `WL82 UBOOT1.00` mass-storage mode used for recovery.

## Bluetooth

- Two stacks: JieLi's binary libraries (the default) or fm1-base's own stack (`ble_stack = "own"`, from Optimist). The own stack is smaller and supports pairing, central, and A2DP.
- Peripheral: a computer or phone connects for MIDI in/out. Central (`ble_central = true`): the FM-1 connects to a MIDI device too. Both links come in as `PORT_BLE`; `plat_midi_in_from()` distinguishes them.
- Pairing (`ble_pairing = true`, own stack): LE legacy pairing, the bond kept in `OBJ_BLE`. A device asking for a code gets one on screen (`plat_ble_passkey`).
- A2DP (`bt_audio = true`, own stack): audio to headphones/speakers while MIDI shares the radio. Expect 150–300 ms latency: for listening, not for playing in time. The FM-1's own output is muted while streaming.
- The own stack has one MIDI link at a time; JieLi's keeps two.
- Bluetooth starts at power-on unless the app saves a setting and uses `plat_ble_enable` / `APP_BLE_AT_BOOT`.
- Different firmwares have different keys: re-pair after switching firmware.

## WiFi

- JieLi binary stacks: WiFi (`wifi = true`) or BLE, not both. The WiFi station uses lwIP. Check the selected revision for network storage and connection behavior.
- Socket code runs in a task of its own (`plat_net_task`, 8 KiB stack). Never do a socket call in the main loop or the render.
- WiFi affects memory budgets; check the linker map and use smaller canvas strips if needed.
- The pinned own stacks document concurrent Bluetooth and WiFi: `ble = true`, `ble_stack = "own"`, `wifi = true`, `wifi_stack = "own"`. Own WiFi uses bounded main-loop steps and UDP, not lwIP/TCP/DNS. This is source-supported, not hardware-validated here.
- Optional Ableton Link is GPL-3.0-only. See the [pinned platform README](https://github.com/charlesvestal/fm1-base/blob/97bb325e54d1f5a2187228956a350a2416f1c9f7/README.md) and [licensing notes](https://github.com/charlesvestal/fm1-base/blob/97bb325e54d1f5a2187228956a350a2416f1c9f7/LICENSING.md); GPL combinations with JieLi binary libraries require applicable additional permissions.

## Pitfalls

- Assuming USB host and a computer can coexist: they cannot.
- Assuming any radio stack combination can coexist: the pinned own stacks support both; the JieLi binary stacks do not.
- Sending a note-on without reserved room for its note-off.
- Blocking the main loop while waiting for a BLE pairing code or a USB device.
- Leaving the radio on when the instrument does not need it: it costs RAM, power and boot time.
- Confusing the app's MSC disk with the ROM-boot recovery disk.
