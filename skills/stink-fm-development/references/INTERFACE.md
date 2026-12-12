# Interface: screen, panel, LEDs and keys

Read the foundation's `references/HARDWARE.md` for the pin-level map. This covers how an app talks to the interface in fm1-base.

## The screen

- 240 × 240 colour LCD, ST7789-class, SPI1. Drawing goes through the BSP `lcd_*` calls and fm1-base's `gfx.c`.
- `app_frame()` runs at about 60 Hz from the main loop and draws the UI.
- Fonts come from the project's font set (`FONT_S`, `FONT_M`, `FONT_L`, ...); `font_full = ["L"]` adds lower case to a big font. `APP_BIG_FONT` chooses the splash/panel face.
- Palettes come from `APP_PALETTE`; `RGB(r,g,b)` builds a colour.
- **Canvas strips:** for a big off-screen canvas, `APP_CANVAS_PX` sizes it and the app draws in horizontal strips (for example 240 × 24 or 240 × 48 rows) to fit the pool. Full-screen redraws are expensive over SPI; redraw only what changed.
- Text strings live in `words.tsv` (generated into `gen/*_words.h`), which also feeds the screen reader.

## The panel

| Control | Count | Names |
|---|---|---|
| Keys | 27 | F3–G5 (16 white, 11 black) |
| Buttons | 14 | FX SEL ENV LFO EDIT GLO HOME SAVE ARP SEQ PLAY REC OCT− OCT+ |
| Encoders | 7 | SELECT ALGORITHM PRESETS KNOB 1–4 |

API in `plat.h`: `plat_buttons()` (held bits), `plat_keys()` (held key bits), `plat_enc(role)` (detents since the last call, clockwise positive), `plat_master()` (0..4096).

The panel map is calibrated on the unit: hold OCT− and OCT+ at power-on and teach each label. The calibration is kept in `OBJ_PANEL` and `.noinit`. Never assume the default map on a given unit without checking.

Input is scanned by a 10 kHz timer ISR with debouncing. The main loop takes edges and encoder steps; do not do heavy work in the scan.

## LEDs

- `plat_lights(buttons, keys, dim_buttons, dim_keys, glow)`: bright and dim sets, glow level 0/1/2.
- `plat_lights_mid(buttons, keys)`: the third, mid level (~12 % of lit, ~8 % with glow 1).
- `plat_leds(buttons, keys)`: the simple form.
- `plat_glow(on)`, `plat_play_red(red)`: global glow and PLAY's red/green state. `LED_PLAY_GREEN` is PLAY's second LED.
- The hardware supports dim, breathing and steady mid levels on the 11 × 4 matrix. Use them for state you want visible without the screen.

LEDs and analog key reads share columns: a lit LED in a column can lift its keys' analog readings. The platform's `FM1_INPUT_LED_OK` hook exists for that; if you enable velocity/pressure, test with LEDs on.

## Velocity and pressure

Off by default. With `APP_KEY_SENSE` and `plat_sense(1)`, the scan reads analog rows PA7/PA8 and probes the top row; the app receives `app_key_sample`, `app_key_drive` and `app_key_probe`. This is optional and not a uniform pressure guarantee across all keys. Host scripts can inject velocity (`key K down VEL PRESS`, `tapkey K VEL`).

## MIDI on the panel side

Panel changes commonly map to CCs, and incoming notes/CCs can drive the same parameters. Decide the mapping once and document it; avoid two paths fighting over one parameter.

## Accessibility

The FM-1 has a screen reader: call `app_say(text_a, text_b)` with short, meaningful phrases, and provide a `speakdump` view for every page. Words come from `words.tsv`. The host simulator can print every SAY (`listen`, `said`, `where`, `speakdump`), which is the cheapest way to test accessibility.

## UI design constraints

- 240 × 240, no touch, 27 keys, 7 encoders, 14 buttons. Everything must be reachable with those.
- Legibility at arm's length: large type, strong contrast, few colours.
- Redraw in strips and only what changed.
- Show state, not just labels: the player should see what the instrument is doing.
- Never block the main loop for a long animation; the audio interrupt must keep being served.

## Host testing

The host simulator can press buttons, play keys, turn encoders, dump LEDs, save PNG screenshots and dump the screen as raw pixels. See [TESTING.md](TESTING.md) for the command list. Use it to verify every screen and control before a device test.
