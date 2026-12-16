# 04 · DC26 board on the feeder motor end (sensor + mainboard connectors)

Logged 2026-11-27. Photo: dc26-sensor-connector.

> **Provenance.** Everything here is [Measured] on one AMS 2 Pro unit on the date given, unless the line carries a [Published] tag. No claim here is marked **New** yet: a prior-art search for the hardware findings is still open (see the [AMS 2 Pro README](../README.md#provenance)).

| DC26 board and 3-pin sensor connector | Sensor board | 9-pin connector on the motor end |
|---|---|---|
| ![DC26 board](../photos/04-dc26-filament-sensor-board/dc26-sensor-connector.jpg) | ![Sensor board](../photos/04-dc26-filament-sensor-board/IMG_0586.jpg) | ![9-pin connector](../photos/04-dc26-filament-sensor-board/motor-mainboard-connector.jpg) |

## What it is

A round black board silkscreened **DC26**, mounted on the end of the feeder motor (central hole for the shaft), (a second line ends in "-03"; the rest is hidden), with a central hole and a white 3-pin connector. Its cable runs to the sensor beside the filament shaft in the feeder.

**Sensor board photos, IMG_0583 to 0586 (only IMG_0586 is published):** a small black board under the clear cover, silkscreened **A00239 03** and "DC.." with "52", a 4-pin connector, one screw, and a round magnet or bearing ring beside it. Noted at the bench: this is the small 3-wire sensor pinned out earlier.

## Meter readings on the 3-pin connector (2026-11-27)

Pins numbered left to right as held during the sweep; **pin 1 = left** (2026-11-27). Meter in **diode mode**, so readings are mV (2026-11-27).

| Red probe | Black probe | Reading |
|---|---|---|
| 1 | 2 | 722 |
| 1 | 3 | 612 |
| 2 | 1 | 1411 |
| 3 | 1 | 1022, and dropping |

## 9-pin mainboard connector on the motor end (2026-11-27)

**Superseded by [part 05](05-feeder-board-9pin-pinout.md)**, which identifies every pin with the board powered. The sweep below is kept as the original record.

Photo: motor-mainboard-connector. Pins numbered as held during the sweep. Assumed same meter setup as the 3-pin sweep (diode mode, mV), not separately confirmed; "—" = no reading. Only red-on-lower-pin was measured, except as noted.

| Red | Black | Reading |
|---|---|---|
| 1 | 2 | 1253 |
| 1 | 3 | 1013 |
| 1 | 7 | 1027, dropping |
| 1 | 4, 5, 6, 8, 9 | — |
| 2 | 3 | 1414, dropping |
| 2 | 7 | 1410, dropping |
| 2 | 4, 5, 6, 8, 9 | — |
| 3 | 7 | **000** |
| 3 | 4, 5, 6, 8, 9 | — |
| 4 | 7 | 1148 |
| 4 | 5, 6, 8, 9 | — |
| 5 | 7 | 1148 |
| 5 | 6, 8, 9 | — |
| 6 | 7, 8, 9 | — |
| 7 | 8, 9 | — |
| 8 | 9 | **000** |

**Reading of the sweep (hypothesis, not confirmed):**
- 3 and 7 are one net. Every live pin reads to it, so it's most likely **GND**.
- 8 and 9 read 000 to each other and nothing to anything else: most likely the **two motor leads** (a brushed motor winding reads near zero).
- 1 and 2 charge a capacitor to GND: likely **supply rails**.
- 4 and 5 read the same 1148 to GND: likely a **matched pair of signals** (for example an encoder A/B or two sensor outputs).
- 6 reads nothing to any pin: unused, or only reachable in the other probe direction.
- The 3-pin sensor cable (above) probably lands on 1/2 (supply), 3/7 (GND) and 4 or 5 (signal). Not checked.

## Observations

- The readings change with probe direction, so these are semiconductor junctions, not plain resistors. Confirmed diode mode, so these are forward drops in mV.
- Hypothesis, not confirmed: pin 1 is GND (red on pin 1 reads one diode drop to both other pins, as protection diodes do). A reading that keeps dropping usually means the meter is charging a capacitor, which would make pin 3 the supply pin and pin 2 the signal.

## Still to capture

- The reverse direction for pins 4, 5, 6 and 8/9 to GND, to confirm the roles above.
- Full silkscreen text; what the sensor is (Hall, optical).
