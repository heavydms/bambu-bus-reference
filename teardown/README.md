# AMS 2 Pro teardown

Part-by-part notes, measurements, photos and electrical data from taking apart an AMS 2 Pro. It complements the
bus reference in the [top-level README](../README.md): the bus covers what the AMS says to the printer, and this
covers what is inside a slot. Same disclaimer applies: unofficial, may be wrong, use at your own risk.

All dimensions are in **mm**, measured with calipers unless noted.

![Feeder board 9-pin connector](img/feeder9_pinmap.png)

## Parts

| ID | Part | Photos | Data | Logged |
|---|---|---|---|---|
| 01 | [Driven support sleeve assembly](parts/01-driven-support-sleeve-assembly.md) | 19 | 11 measured, 2 derived | 2026-11-25 |
| 02 | [Active support shaft assembly](parts/02-active-support-shaft-assembly.md) | 20 | 9 measured | 2026-11-25 |
| 03 | [Feeder drive gear](parts/03-feeder-drive-gear.md) | 16 | 5 measured, 1 derived | 2026-11-27 |
| 04 | [DC26 board on the feeder motor end](parts/04-dc26-filament-sensor-board.md) | 3 | First diode-mode sweeps of the 3-pin and 9-pin connectors | 2026-11-27 |
| 05 | [Feeder board 9-pin connector](parts/05-feeder-board-9pin-pinout.md) | 6 figures, 2 video stills | Full pinout, powered voltages, LED PWM, filament sensor, motor drive | 2026-11-29 |

### Feeder board 9-pin connector at a glance

| Pin | Role |
|---|---|
| 1 | 3.3 V supply |
| 2 | Filament-present sensor at the feeder neck (analog: ~0.91 V empty, ~0.35 V with filament) |
| 3, 7 | Ground |
| 4 | Slot LED color A (100 Hz PWM) |
| 5 | Slot LED color B (100 Hz PWM), plus a 0.71 s pulse at power-on |
| 6 | ~5 V supply |
| 8, 9 | Feeder motor (brushed, ~10 to 12 Ω). Both at 10.3 V idle (braked); forward jogs up to about +4 V, rewind up to about −8.6 V |

## Layout

```
teardown/
  README.md                 this index
  measurements.csv          one row per mechanical measurement
  photos.csv                one row per photo, with description (some not published, see the note column)
  parts/NN-part-slug.md     one note per part: summary, measurements, photos, observations
  photos/NN-part-slug/      photos, resized to 1600 px, metadata removed
  data/NN-part-slug/        raw electrical data: meter logs (CSV) and logic analyzer captures (sigrok .sr)
  img/                      figures rendered from the data (tools/mkfigs_teardown.py)
```

## Conventions

- **Part ID** = two-digit sequence + kebab-case name, in the order parts come off. The same ID is used in folders, CSVs and the part note.
- **Photos** keep the phone's filename (`IMG_0512`). Photos showing a computer screen or a part serial label are not published.
- **measurements.csv** columns: `part_id, feature, value_mm, kind, photo_refs, notes`. `kind` is `measured` (read off calipers or a ruler, including ruler readings taken from a photo, which the note says) or `derived` (calculated from measured values).
- Rows are appended; existing rows are only rewritten to fix an error, which the row notes.

## Bench

- Meter: OWON XDM1041, logged over USB serial through [RustyMeter](https://github.com/markusdd/rusty_meter)'s agent socket. Scripts in [`tools/bench/`](../tools/bench/).
- Logic analyzer: FX2-based 8-channel analyzer with sigrok (`fx2lafw`), 1 MS/s.
- Keep the logic analyzer off pin 2 (it disturbs the analog sensor and the AMS then refuses to load) and off pins 8 and 9 (10 V).
- The meter link can stall silently: check that the reading timestamp keeps advancing before trusting a run.
