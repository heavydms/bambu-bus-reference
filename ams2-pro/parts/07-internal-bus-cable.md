# 07 · Internal bus cable (power board to mainboard)

Logged 2026-12-17. The 14-pin cable from the power board to the mainboard, beside the [internal power cable (part 06)](06-internal-power-cable.md). Like part 06, both housings face the same way, so pin numbers mirror end to end (2026-12-16). Everything below uses the numbering at the **power board** end.

> **Provenance.** Everything here is [Measured] on one AMS 2 Pro unit on the date given, unless the line carries a [Published] tag. No claim here is marked **New** yet: a prior-art search for the hardware findings is still open (see the [AMS 2 Pro README](../README.md#provenance)).

Continuity readings, unpowered, on the **right-hand** external 6-pin port as seen from outside (the port beside the DC jack in the last photo). Raw list: [`../data/07-internal-bus-cable/internal-bus-continuity.csv`](../data/07-internal-bus-cable/internal-bus-continuity.csv). External bus pin roles are from the [bus reference](../../bus/README.md#31-six-pin-port-pinout): 1 = 24 V, 2 = GND, 3 = RS-485 (−), 4 = RS-485 (+), 5 and 6 = buffer PWM.

## Pin map

| Internal bus pin | Connects to | Role (from the external bus roles) |
|---|---|---|
| 1 | External bus pin 5 | Buffer PWM |
| 2 | External bus pin 6 | Buffer PWM (complement) |
| 3 | External bus pin 2, airflow connectors pin 3 | Ground |
| 4 | External bus pin 3 | RS-485 (−) |
| 5 | External bus pin 4 | RS-485 (+) |
| 6 | External bus pin 2, airflow connectors pin 3 | Ground |
| 7 | Right airflow connector pin 4 | Right connector, own line |
| 8 | Left airflow connector pin 4 | Left connector, own line |
| 9 | Both airflow connectors pin 5 | Shared by both connectors |
| 10 | External bus pin 2, airflow connectors pin 3 | Ground |
| 11 | Right airflow connector pin 1 | Right connector |
| 12 | Right airflow connector pin 2 | Right connector |
| 13 | Left airflow connector pin 1 | Left connector |
| 14 | Left airflow connector pin 2 | Left connector |

## What it shows

- **The external bus passes straight through to the mainboard**: RS-485 on internal pins 4 and 5, buffer PWM on 1 and 2, with three ground pins (3, 6, 10). There's no transceiver or buffer on the power board for these lines. External bus pin 1 (24 V) is not on this cable; it reaches the mainboard on pin 4 of the power cable (part 06).
- **The power board also routes the two small white 5-pin connectors** ("airflow" and "vent" in the bench notes are the same connectors; left and right as in the photos below, where the two sit side by side) through to the mainboard. Each one has two lines of its own on pins 1 and 2, ground on pin 3, its own line on pin 4, and a line shared with the other connector on pin 5. They probably go to the air intake and vent assembly. What each pin carries (supply, PWM, tach, a damper motor or a sensor) isn't measured yet.
- Only one external 6-pin port is on this cable, which matches the earlier finding that the two ports share only ground. The mainboard must relay the bus to the other port by its own route.

## Photos

| | | |
|---|---|---|
| ![](../photos/07-internal-bus-cable/power-board-bus-1.jpg) | ![](../photos/07-internal-bus-cable/power-board-bus-2.jpg) | ![](../photos/07-internal-bus-cable/power-board-bus-3.jpg) |
| ![](../photos/07-internal-bus-cable/power-board-bus-4.jpg) | ![](../photos/07-internal-bus-cable/power-board-bus-5.jpg) | |

## Still to capture

- Which end of each 5-pin airflow connector is pin 1, and what's plugged into them.
- The connector part numbers on both ends and the wire gauge.
- What each airflow connector pin carries, powered.
