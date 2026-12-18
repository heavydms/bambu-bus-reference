# 05 · Feeder motor cable connector pinout

Same 9-pin connector swept in [part 04](04-dc26-filament-sensor-board.md) (photo `motor-mainboard-connector`), now fully identified with the board powered. This is where the feeder motor cable (Bambu's name; one of four in the [AMS 2 Pro Cable Pack](https://wiki.bambulab.com/en/ams-2-pro/maintenance/ams-2-pro-cable-pack)) runs from the feeder unit to the mainboard [Published: [Bambu wiki, cable pack](https://wiki.bambulab.com/en/ams-2-pro/maintenance/ams-2-pro-cable-pack)]. It carries the feeder motor, the feeder's filament sensor, the slot LED and their supplies. Pin numbering here: pin 1 is the pin nearest the small 2-pin plug. Check it against part 04's "as held during the sweep" numbering before mixing the two tables.

Measured 2026-11-28 to 2026-11-29 with an OWON XDM1041 driven through RustyMeter. The pair readings were taken unpowered with the board disconnected. The voltages in the summary were taken with the board plugged into the AMS and powered. Pin 1 is the pin nearest the small 2-pin plug. Raw readings are in [`../data/05-feeder-board-9pin-pinout/meter/pinout.csv`](../data/05-feeder-board-9pin-pinout/meter/pinout.csv), and discarded readings are in `superseded.csv` beside it. The logic analyzer captures (sigrok `.sr`) are not published; the figures below are rendered from them.

> **Provenance.** Everything here is [Measured] on one AMS 2 Pro unit on the date given, unless the line carries a [Published] tag. No claim here is marked **New** yet: a prior-art search for the hardware findings is still open (see the [AMS 2 Pro README](../README.md#provenance)).
 Every capacitance value was checked against the meter's screen, except 1-2.

![The 9-pin connector on the feeder motor board](../photos/04-dc26-filament-sensor-board/motor-mainboard-connector.jpg)

![Feeder board 9-pin connector map](../img/feeder9_pinmap.png)

## Summary (powered test confirmed, 2026-11-29)

All voltages are with the board plugged into the AMS and powered, measured against pin 3. Pins 6 and 2 were measured against pin 2, then converted using pin 3 = pin 2 − 0.914 V.

| Pin | Powered voltage vs pin 3 | Role | Unpowered evidence |
|---|---|---|---|
| 1 | **3.30 V** (measured directly) | **3.3 V logic supply** | 16.2 kΩ to pins 3 and 7; 4.0 µF to pin 6 |
| 2 | Analog: ~0.91 V with no filament at the neck, ~0.35 V with filament present (meter, run7, 2026-11-29). Dropped ~12 s after loading started and returned ~5 s after unloading | **Filament-present sensor at the feeder neck (analog).** Do not put the logic analyzer on it: its input pull-ups shift the level and the AMS then refuses to load | Protection diode into pin 1 |
| 3 | **0 V** | **Ground** | 6.42 µF to pin 6 |
| 4 | 100 Hz PWM, 1.7 ms pulses (17% duty); the meter averages it to ~0.53 V | **Slot LED, color A (bi-color LED; confirmed 2026-11-29).** Startup: ~0.8 s bursts every 2.4 s (blink). Idle with filament: continuous PWM (solid). Also short ~0.23 s bursts every 0.75 s (fast blink) | Open when unpowered |
| 5 | One 0.71 s high pulse at power-on; during loading, bursts of 0.9 ms pulses every 10 ms (100 Hz, ~9% duty), ~0.5 s on / ~0.7 s off | **Slot LED, color B (second die of the same bi-color LED; confirmed 2026-11-29).** Flashes during filament loading | 1.57 V diode path into pin 1 |
| 6 | **~5.0 V** (4.11 V vs pin 2) | **5 V supply** | Capacitors to pins 1, 3, 7 |
| 7 | **0 V** (identical to pin 3) | **Ground (second pin)** | Twin of pin 3 in every test |
| 8 | **10.33 V** | **Motor lead** | ~10 to 12 Ω to pin 9 |
| 9 | **10.33 V** | **Motor lead** | Spinning the shaft makes up to 175 mV |

Pins 8 and 9 both sit at 10.33 V while idle. The motor driver appears to hold both leads at its high-side supply, so the motor has no voltage across it and stays braked. A ~10 to 12 V motor supply comes through the driver, not through a separate pin on this connector.

![Connector voltages at power-on](../img/feeder9_poweron.png)

The earlier unpowered guesses, "pin 6 is ground" and then "pin 1 is ground", were wrong. The powered readings settle it: ground is pins 3 and 7.

## Signals

**LEDs (pins 4 and 5).** One bi-color LED on the small board at the base of the worm, three wires: common plus one per color. Both colors are driven with 100 Hz PWM. Color A (pin 4) blinks in ~0.8 s bursts during startup and runs continuously once the slot is idle with filament. Color B (pin 5) gives one 0.71 s pulse at power-on and flashes during loading.

![LED A PWM](../img/feeder9_led_a_pwm.png)

![LED B during load](../img/feeder9_led_b_load.png)

**Filament sensor (pin 2).** Analog, about 0.91 V with the neck empty and 0.35 V with filament present. Measure it with a meter only: the logic analyzer's input pull-ups shifted the level enough that the AMS refused to load.

![Filament sensor](../img/feeder9_filament_sensor.png)

**Motor (pins 8 and 9).** Brushed, about 10 to 12 Ω. Both leads sit at 10.3 V while idle (braked). During a filament insert the driver jogs forward at up to +4.2 V average and rewinds at up to −8.6 V average (meter readings of a PWM drive).

![Motor during insert](../img/feeder9_motor_insert.png)

| Forward jog | Rewind |
|---|---|
| ![Meter reading a forward jog](../img/feeder9_meter_forward_jog.jpg) | ![Meter reading the rewind](../img/feeder9_meter_rewind.jpg) |

## Pair readings

"Fwd" is red on the first pin, "rev" is red on the second.

| Pair | Resistance fwd / rev | Diode fwd / rev | Capacitance | Notes |
|---|---|---|---|---|
| 1-2 | 1.63 MΩ / 2.10 MΩ | 1.18 V / 0.66 V | 0 (screen not checked) | |
| 1-3 | 16.2 kΩ / 16.2 kΩ | 0.88 V / overload | overload | |
| 1-4 | overload / 19.5 MΩ | overload / overload | overload | |
| 1-5 | overload / 19.5 MΩ | overload / 1.57 V | 0 | |
| 1-6 | climbing (capacitor) / overload | overload / overload | 4.01 µF | |
| 1-7 | 16.2 kΩ / 16.2 kΩ | 0.89 V / overload | overload | twin of 1-3 |
| 1-8 | open / open | open / open | 0 | |
| 1-9 | open / open | open / open | 0 | |
| 6-2 | 30.7 MΩ / 34.9 MΩ | overload / overload | 0 | |
| 6-3 | climbing / 4.1 MΩ climbing | overload / overload | 6.42 µF | |
| 6-4 | open / open | open / open | 0 | |
| 6-5 | open / 45 MΩ | open / overload | 0 | |
| 6-7 | open / open | open / open | 6.44 µF | twin of 6-3 |
| 6-8 | open / open | open / open | 0 | |
| 6-9 | open / open | open / open | 0 | |
| 4-5, 4-8, 4-9, 5-8, 5-9 | open both ways | open both ways | 0 | |
| 8-9 | 12.05 Ω / 9.86 Ω | 0.004 V / 0.004 V | overload | motor winding; back-EMF up to 175 mV when spun by hand |

## Open questions

- **Earlier analyzer captures (before 02:20 on 2026-11-30) are unreliable.** The breadboard wiring was off, so channels didn't match pins. The verified capture is `run3_1m.sr` (not published) with [`run3_pin4_meter.csv`](../data/05-feeder-board-9pin-pinout/meter/run3_pin4_meter.csv).
- **Pin 6 vs pin 3 directly.** Pin 6's ~5.0 V is calculated from two readings. A direct pin 6 vs pin 3 reading would confirm it.
- **Motor drive (meter across 8 to 9, red on 8, run8, 2026-11-29):** idle 0 V (both leads at 10.33 V, braked). On filament insert the AMS pulsed the motor at **+3 to +4.2 V average** (pin 8 positive) in ~2 s bursts, then a **−8.4 V** (pin 9 positive) run for ~4 s, the feeder turning backward to rewind the spool. These are averaged readings, so the driver is probably PWM-ing a ~10.3 V supply (~40% duty forward, ~80% reverse). The meter link stalled ~90 s into the run, so the last minute is missing. A scope or a divided-down analyzer channel would show the actual PWM.

## Not measured

- Pins 2 through 9 against each other, beyond the pairs listed above (for example 2-3, 3-7).
- Powered readings while the motor is commanded to move.

## Feeder motor and internal hub motor

The AMS 2 Pro moves filament with two drives. Each feeder unit gives the first-stage drive, and the internal hub's brushless motor gives the second-stage drive once a Hall sensor in the hub sees the filament arrive. When filament is pulled back, the active support shaft turns the spool to rewind it [Published: [Bambu wiki, module intro](https://wiki.bambulab.com/en/ams-2-pro/manual/intro-and-connection-guide), [internal hub unit](https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-internal-hub-unit)].

The recording below matches that [Measured: 2026-11-29]. The feeder motor runs only in short forward jogs while the filament is inserted, then in reverse runs of a few seconds that rewind the spool. It sits at 0 V for most of the routine. In the video, the feeder's gears are visibly still and disengaged while the filament keeps moving, which is the internal hub doing the work.

### Insert routine read from the meter screen (video IMG_0618, 2026-11-29)

Meter on manual 50 V range, red on pin 8, black on pin 9, one frame per second:

| Video time | Motor voltage | Phase |
|---|---|---|
| 0 to 10 s | 0 V | idle |
| 11 to 17 s | jogs alternating +4.19, +0.29, −0.43, +2.55, −2.85, +3.62, +2.77 V | back-and-forth seating |
| 18 to 24 s | 0 V | still |
| 25 to 29 s | −0.85, −7.50, −8.13 V, then +3.64, +1.93 V | short rewind, then forward |
| 30 to 42 s | 0 V | still |
| 43 to 48 s | −7.68, −8.45, −8.45, −8.55, −8.55, −0.55 V | ~5 s sustained rewind |
| 49 s on | 0 V | idle |

Peak forward seen: +4.19 V. Peak reverse: −8.55 V (pin 9 positive). The feeder motor is off for most of the routine; the internal hub motor moves the filament in those windows.

## Files

| Path | What |
|---|---|
| `ams2-pro/data/05-feeder-board-9pin-pinout/meter/pinout.csv` | Every logged meter reading (pair sweeps, powered voltages), one row each |
| `.../meter/superseded.csv` | Readings discarded and why (stale meter link, wrong mode, residual charge) |
| `.../meter/run*.csv`, `powered_*.csv`, `motor_spin_*.csv` | Time-series meter logs from individual runs |
| `*.sr` (not published) | sigrok captures. Channel mapping, verified by grounding each input: CH0 = pin 2, CH2 = pin 4, CH3 = pin 5. In run5 and run7 the pin 2 lead was removed (see the filament-sensor note). Earlier captures with a misaligned breadboard were discarded |
| [`tools/ams2-pro/bench/`](../../tools/ams2-pro/bench/) | Scripts used: RustyMeter agent socket helper (`rm.sh`), per-pair mode sweep (`sweep.sh`, `log.py`), powered recorder (`powered.py`), meter time logger (`meterlog.py`), analyzer channel snapshot (`scan.sh`) |

The two insert-routine videos are not published; the stills above and the motor chart come from the second one.

Figures: `python tools/ams2-pro/mkfigs_teardown.py <capture dir> ams2-pro/img` (needs numpy and matplotlib).
