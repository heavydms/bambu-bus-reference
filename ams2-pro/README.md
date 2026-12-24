# AMS 2 Pro hardware

Part-by-part notes, measurements, photos and electrical data from taking apart one Bambu Lab AMS 2 Pro.
The bus it talks to the printer over is in [`bus/`](../bus/README.md).

Unofficial and reverse-engineered: it may be wrong, and it is not affiliated with Bambu Lab. See the
[disclaimer](../README.md#disclaimer). All dimensions are in **mm**, measured with calipers unless noted.

**Use at your own risk.** Opening the AMS and probing powered boards can damage it, your printer or your test
gear, and may affect your warranty. The feeder motor pins carry about 10 V. Power everything off before
plugging, unplugging or moving probes.

## Contents

- [The unit, by subsystem](#the-unit-by-subsystem)
- [Parts catalog](#parts-catalog)
- [Key findings](#key-findings)
- [Provenance](#provenance)
- [Files](#files)
- [Bench](#bench)
- [Sources](#sources)

## The unit, by subsystem

The AMS 2 Pro holds four spools and feeds filament to the printer. Subsystem names and descriptions are
Bambu's own [Published: [Bambu wiki, module intro][intro], [disassembly][disasm]].

| Subsystem | What it is | Status here |
|---|---|---|
| Support shafts | An active support shaft assembly and a driven support sleeve assembly per slot. The spool rests on them, and the active shaft turns the spool to rewind filament [Published: [module intro][intro]] | Parts [01](parts/01-driven-support-sleeve-assembly.md), [02](parts/02-active-support-shaft-assembly.md) measured |
| Feeder units (4) | One per slot, each with its own motor, gears and filament sensor. Pulls filament in when it's inserted and drives the active support shaft to rewind [Published: [feeder unit][feeder]] | Parts [03](parts/03-feeder-drive-gear.md), [04](parts/04-dc26-filament-sensor-board.md), [05](parts/05-feeder-board-9pin-pinout.md); feeder motor cable connector fully pinned out |
| Internal hub | At the rear. Merges the four slots into one outlet. Four Hall sensors, a magnetic rotary encoder (the odometer) and a brushless 3520 motor with an extrusion wheel, which gives the second-stage drive to the printer and pulls filament back [Published: [internal hub][hub]] | To do |
| Mainboard | Connects every functional component; 18 cables plug into it [Published: [mainboard][mainboard]] | Main chips identified in [part 08](parts/08-mainboard-rfid.md); microcontroller and full board to do |
| Power board | At the rear. Takes DC power from the printer over the 4-pin or 6-pin Bambu bus cable, passes it to the mainboard, and does some communication switching [Published: [power board][power]]. The 6-pin bus port pinout is in [bus section 3.1](../bus/README.md#31-six-pin-port-pinout) | Ports, header and main parts traced in [part 06](parts/06-internal-power-cable.md) |
| Internal cabling | The cables that join the boards inside the AMS [Published: [cable pack][cables]] | Parts [06](parts/06-internal-power-cable.md) (power cable), [07](parts/07-internal-bus-cable.md) (bus cable) |
| Drying | Two heating units (heater, fan and NTC sensor each; left serves slots 1 and 2, right serves 3 and 4), an air intake and a vent assembly, a humidity and temperature sensor, and desiccant. Up to 65 °C [Published: [heating unit][heat], [air intake and vent][air]] | To do |
| RFID system | Two RFID coils that read the tags on Bambu filament spools [Published: [module intro][intro]] | Reader chip, antenna and drive signal in [part 08](parts/08-mainboard-rfid.md) (the tag data on the bus is in [bus section 6.5](../bus/README.md#65-0x0211-tray-record-151-byte-a-p-reply)) |
| Housing | Main frame assembly, top lid, bottom cover unit and the lid's sealing ring [Published: [disassembly][disasm]] | To do |

## Parts catalog

Part IDs are a two-digit sequence in the order parts came off, across all subsystems. The same ID is used
for the note, the photo folder, the data folder and the CSV rows.

### Support shafts

| ID | Part | Photos | Data | Logged |
|---|---|---|---|---|
| 01 | [Driven support sleeve assembly](parts/01-driven-support-sleeve-assembly.md) | 2 | 11 measured, 2 derived | 2026-11-25 |
| 02 | [Active support shaft assembly](parts/02-active-support-shaft-assembly.md) | 1 | 9 measured | 2026-11-25 |

### Feeder units

| ID | Part | Photos | Data | Logged |
|---|---|---|---|---|
| 03 | [Feeder unit drive gear](parts/03-feeder-drive-gear.md) | 9 | 5 measured, 1 derived | 2026-11-27 |
| 04 | [DC26 board on the feeder motor end](parts/04-dc26-filament-sensor-board.md) | 3 | First diode-mode sweeps of the 3-pin and 9-pin connectors | 2026-11-27 |
| 05 | [Feeder motor cable connector pinout](parts/05-feeder-board-9pin-pinout.md) | 6 figures, 2 video stills | Full pinout, powered voltages, LED PWM, filament sensor, motor drive | 2026-11-29 |

### Internal cabling

| ID | Part | Photos | Data | Logged |
|---|---|---|---|---|
| 06 | [Internal power cable](parts/06-internal-power-cable.md) | 21, 1 figure | Connector part number, pin map, wire spec, pin roles (two 24 V feeds), power board tracing (P30 MOSFET, R010 shunt, 358A) | 2026-12-09, 2026-12-16 |
| 07 | [Internal bus cable](parts/07-internal-bus-cable.md) | 5 | 14-pin continuity map to the external bus, airflow and vent connectors | 2026-12-17 |

### Mainboard and RFID

| ID | Part | Photos | Data | Logged |
|---|---|---|---|---|
| 08 | [Mainboard chips and the RFID system](parts/08-mainboard-rfid.md) | 4, 2 figures | Chip markings, FM17580 pin map (from the datasheet), antenna impedance, reader drive voltage | 2026-12-18 to 2026-12-22 |

## Key findings

| Finding | Detail | Tag |
|---|---|---|
| Feeder motor cable, 9 pins | 1 = 3.3 V, 2 = filament sensor at the feeder neck (analog, ~0.91 V empty, ~0.35 V loaded), 3 and 7 = GND, 4 = slot LED color A, 5 = slot LED color B, 6 = ~5 V, 8/9 = brushed motor (both at 10.3 V when idle, so braked) | [Measured: 2026-11-29] ([part 05](parts/05-feeder-board-9pin-pinout.md)) |
| Feeder motor only seats and rewinds | During an insert the feeder motor jogs forward (up to +4.2 V average) and rewinds (to −8.6 V); the internal hub motor does the long pulls | [Measured: 2026-11-29]; two-stage drive [Published: [module intro][intro], [internal hub][hub]] |
| Spool drive gears | Active shaft gear 30 T, OD 15.86, module 0.5; feeder gear 32 T, OD 16.44, module 0.5; feeder driven through a worm | [Measured: 2026-11-27] ([02](parts/02-active-support-shaft-assembly.md), [03](parts/03-feeder-drive-gear.md)) |
| Spool support spacing | Sleeve slot to active shaft slot, 183.5 center to center (ruler read from photos, ±0.5) | [Measured: 2026-11-25] ([01](parts/01-driven-support-sleeve-assembly.md)) |
| Support bearings | 8 × 3 × 4, a standard 693 | [Measured: 2026-11-25], size [Published: [NSK 693ZZ][nsk693]] |
| Two 24 V feeds | Bus pin 1 is hard-wired to the mainboard's 24 V; the DC jack reaches the mainboard on its own wire through a P30 MOSFET. The two external bus ports are wired pin for pin | [Measured: 2026-12-16] ([part 06](parts/06-internal-power-cable.md)) |
| Bus straight through to the mainboard | RS-485 and buffer PWM pass from one external port to the mainboard on the 14-pin internal bus cable, with no transceiver on the power board | [Measured: 2026-12-16] ([part 07](parts/07-internal-bus-cable.md)) |
| Internal power cable | Molex Micro-Fit 3.0 43645-0400 both ends, straight-through so pins mirror (1↔4, 2↔3), 24 AWG UL 1007, tin terminals (43030-0007) | [Measured: 2026-12-09]; parts [Published: [Molex 43645][molex43645], [Octopart 43030-0007][oct7]] |
| RFID reader | Fudan FM17580 on the mainboard, SPI host interface; there is no separate reader board | Marking [Measured: 2026-12-18]; interface [Published: [FM17580 datasheet][fm17580]] ([part 08](parts/08-mainboard-rfid.md)) |
| RFID antenna | 2.03 µH with its cable, self-resonant at 26.85 MHz; driven differentially at about 20 V peak to peak, 13.56 MHz, only during a read (probe compensation not checked) | [Measured: 2026-12-19, 2026-12-22] ([part 08](parts/08-mainboard-rfid.md)) |

## Provenance

The same tags as the bus reference ([bus section 1](../bus/README.md#provenance-tags)):

- **[Published: source]**: a published source states it. Every published source is linked where it's used
  and listed under [Sources](#sources).
- **[Measured: date]**: comes from measurements on one AMS 2 Pro unit on that date. In the part notes, each
  note's header says that unmarked lines are measured, and table rows give the date or photo.
- **New**: not found in any published source after a targeted search. **No hardware finding carries this tag
  yet**, because the prior-art search for the hardware side hasn't been done. Until it is, read every
  [Measured] claim here as "measured, novelty unknown".
- `measurements.csv` marks each row `measured` (calipers, or a ruler read from a photo, which the row notes) or
  `derived` (calculated from measured values).

## Files

```
ams2-pro/
  README.md                 this page
  measurements.csv          one row per mechanical measurement: part_id, feature, value_mm, kind, photo_refs, notes
  photos.csv                one row per photo taken, published or not, with a description
  parts/NN-part-slug.md     one note per part: what it is, measurements, photos, observations, still to capture
  photos/NN-part-slug/      published photos (1600 px, all metadata removed)
  data/NN-part-slug/        raw meter logs (CSV)
  img/                      figures rendered from the data, plus two meter stills
```

- `photos.csv` rows without a path aren't published. Photos that show a computer screen or a part serial
  label are never published, and neither are ruler and caliper shots taken only to read a measurement.
- Logic analyzer captures (`.sr`) and the insert-routine videos are not published; figures and stills from
  them are.
- Rows are appended; an existing row is only rewritten to fix an error, which the row notes.
- Figures: [`tools/ams2-pro/mkfigs_teardown.py`](../tools/ams2-pro/mkfigs_teardown.py) (needs numpy and
  matplotlib), [`tools/ams2-pro/mkfig_power_cable.py`](../tools/ams2-pro/mkfig_power_cable.py) and
  [`tools/ams2-pro/mkfig_fm17580_pins.py`](../tools/ams2-pro/mkfig_fm17580_pins.py).

## Bench

- Meter: OWON XDM1041, logged over USB serial through [RustyMeter](https://github.com/markusdd/rusty_meter)'s
  agent socket. Scripts in [`tools/ams2-pro/bench/`](../tools/ams2-pro/bench/).
- Logic analyzer: FX2-based 8-channel analyzer with sigrok (`fx2lafw`), 1 MS/s.
- On the feeder motor cable connector, keep the logic analyzer off pin 2 (its input pull-ups disturb the analog
  sensor and the AMS then refuses to load) and off pins 8 and 9 (10 V).
- RFID antenna (part 08): tinyVNA for the impedance, OWON oscilloscope with 10X probes for the drive.
- The meter link can stall silently: check that the reading timestamp keeps advancing before trusting a run.

## Sources

| Short name | Link | Used for |
|---|---|---|
| Bambu wiki, module intro | [AMS 2 Pro Part Introduction and Connection Guide][intro] | Subsystem names and roles, two-stage drive, RFID coils |
| Bambu wiki, disassembly | [AMS 2 Pro disassembly and assembly][disasm] | Part names, 3520 hub motor, housing parts |
| Bambu wiki, feeder unit | [Replace feeder unit][feeder] | Feeder unit, support shaft install and orientation |
| Bambu wiki, internal hub | [Replace internal hub unit and motor][hub] | Hub sensors, encoder, brushless motor, second-stage drive |
| Bambu wiki, cable pack | [AMS 2 Pro cable pack][cables] | Cable names (feeder motor cable) |
| Bambu wiki, mainboard | [Replace mainboard][mainboard] | Mainboard role, 18 cables, RFID coil and 485 cable names |
| Bambu wiki, power board | [Replace power board][power] | Power board role |
| Bambu wiki, heating unit | [Replace heating unit][heat] | Drying hardware, 65 °C |
| Bambu wiki, air intake | [Replace air inlet unit][air] | Air intake and vent |
| NSK | [693ZZ bearing][nsk693] | 693 = 3 × 8 × 4 mm |
| Molex | [43645 series][molex43645], [43030 series][molex43030], [DigiKey 0436450400][dk43645] | Micro-Fit 3.0 housing and terminals |
| Octopart / RS | [43030-0007][oct7], [RS 233-3009][rs7], [43030-0002][oct2], [RS 670-1853][rs2] | Terminal plating and wire range |
| Fudan | [FM17580 datasheet v1.0 (Chinese)][fm17580] | RFID reader function, pin names, SPI speed |
| LCSC | [HR8833MTE][hr8833], [TP75176E][tp75176e] | Motor driver and RS-485 transceiver ratings |
| CCX-Tech | [SA6288 listing][sa6288] | Probable SA6288 function |
| RustyMeter | [markusdd/rusty_meter](https://github.com/markusdd/rusty_meter) | Meter logging (tool, not a fact source) |

Bambu's wiki also publishes a PDF repair guide for the internal hub. It is Bambu's copyright and is linked, not
copied.

[intro]: https://wiki.bambulab.com/en/ams-2-pro/manual/intro-and-connection-guide
[disasm]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/disassembly-and-assembly
[feeder]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-feeder-unit
[hub]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-internal-hub-unit
[cables]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/ams-2-pro-cable-pack
[mainboard]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-mainboard
[power]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-power-board
[heat]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-heating-unit
[air]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-air-inlet-unit
[nsk693]: https://www.oss.nsk.com/products/bearings/ball-bearings/deep-groove-ball-bearings/extra-small-ball-bearings-and-miniature-ball-bearings-metric-series/693zzmc3-apn.html
[fm17580]: https://datasheet.lcsc.com/datasheet/pdf/27d6e6d402f70300d5d9cce6791ae7da.pdf?productCode=C2895152
[hr8833]: https://www.lcsc.com/product-detail/C128666.html
[tp75176e]: https://www.lcsc.com/product-detail/RS-485-RS-422-ICs_3PEAK_C94207.html
[sa6288]: https://www.ccx-tech.com/Product/17869.html
[molex43645]: https://www.molex.com/en-us/products/series-chart/43645
[molex43030]: https://www.molex.com/en-us/products/series-chart/43030
[dk43645]: https://www.digikey.com/en/products/detail/molex/0436450400/268976
[oct7]: https://octopart.com/part/molex/43030-0007
[oct2]: https://octopart.com/part/molex/43030-0002
[rs7]: https://uk.rs-online.com/web/p/crimp-contacts/2333009
[rs2]: https://uk.rs-online.com/web/p/crimp-contacts/6701853
