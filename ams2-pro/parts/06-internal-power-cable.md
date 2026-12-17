# 06 · Internal power cable

Logged 2026-12-09 (photos taken 2026-12-08). A short 4-wire cable inside the AMS that carries power from the power board to the mainboard (confirmed 2026-12-16).

> **Provenance.** Everything here is [Measured] on one AMS 2 Pro unit on the date given, unless the line carries a [Published] tag. No claim here is marked **New** yet: a prior-art search for the hardware findings is still open (see the [AMS 2 Pro README](../README.md#provenance)).

![The whole cable](../photos/06-internal-power-cable/IMG_0791.jpg)

## Summary

| Item | Value | Source |
|---|---|---|
| Connector (both ends) | **Molex 43645-0400** (`0436450400`): Micro-Fit 3.0 receptacle housing, 3.00 mm pitch, single row, 4 circuits, with panel-mount ears | Identified from the housing; series confirmed against the [Molex 43645 series page](https://www.molex.com/en-us/products/series-chart/43645) and [DigiKey listing](https://www.digikey.com/en/products/detail/molex/0436450400/268976) |
| Crimp terminals | Tin-plated (by inspection). Match: **Molex 43030-0007**, Micro-Fit 3.0 female crimp terminal, tin (1.0 µm), 20 to 24 AWG, insulation OD up to 1.85 mm. Gold alternative: 43030-0002 | Specs from [Octopart](https://octopart.com/part/molex/43030-0007) and [RS](https://uk.rs-online.com/web/p/crimp-contacts/2333009) |
| Conductors | 4, all black | Photos |
| Wiring | Straight across, so the pin numbers mirror end to end | Continuity check |
| Wire | **24 AWG, UL style 1007** hookup wire. Jacket print: "AWM 1007 24AWG 80°C 300V VW-1 CR" | Jacket print, IMG_0796 and IMG_0797 |

## Pin map

The two housings are identical and the wires are not crossed, so the wire that sits in pin 1 at one end sits in pin 4 at the other.

| Power board pin | Mainboard pin |
|---|---|
| 1 | 4 |
| 2 | 3 |
| 3 | 2 |
| 4 | 1 |

In short: 1↔4, 2↔3, 3↔2, 4↔1. The internal bus cable between the same two boards is built the same way: both housings face the same direction instead of being flipped, so its pin numbers mirror end to end too (2026-12-16). When probing, name each conductor by the board it's on and its pin there, not just "pin 1".

![End-to-end pin map](../img/power_cable_pinmap.png)

Pin numbers are Molex's circuit numbers for the 43645 housing. Which physical cavity is circuit 1 hasn't been marked on a photo yet.

## Pin roles (power board header, 2026-12-16)

Meter readings at the header on the power board, numbered "pins facing the power board". The first pin of each pair is where the red lead went. Raw readings: [`../data/06-internal-power-cable/power-board-header-meter.csv`](../data/06-internal-power-cable/power-board-header-meter.csv).

| Power board pin | Mainboard pin | Powered | Unpowered | Role (reading of the data) |
|---|---|---|---|---|
| 4 | 1 | **+23.86 V** against pins 3, 2 and 1 | Open (OL) to every other pin in ohms, continuity and diode modes, both directions | **+24 V supply** |
| 3 | 2 | 0 V against pin 2 | 20 Ω to pin 2 (continuity mode swung between 40 and 130 Ω); diode mode 0.05 V | **Ground** |
| 2 | 3 | 0 V against pin 3 | Same as pin 3 | **Ground** |
| 1 | 4 | 1.30 V below pin 2 and 1.40 V below pin 3, yet 23.86 V below pin 4, the same as pins 2 and 3 (floating) | Open to every other pin | **Second +24 V feed, from the DC jack, switched by the P30 MOSFET** (traced 2026-12-16; see below). It floated in these readings because nothing was plugged into the DC jack, so the MOSFET was off |

**So the cable carries two separate 24 V feeds and a shared ground pair:** pin 4 = 24 V from the bus (hard-wired), pin 1 = 24 V from the DC jack (switched), pins 2 and 3 = ground. The mainboard receives both feeds and must select or combine them.

Unpowered, pin 4 shows no path at all to ground, not even a diode drop or a capacitor charging. The 24 V rail is probably behind a switch (a MOSFET or load switch) on the power board that opens when the board is off.

Pins 2 and 3 read 20 Ω and swing in continuity mode rather than reading as a dead short. They may be joined through a low-value part, or the swing may be capacitance charging. They sit at the same voltage when powered, so both count as ground here.

| Power board header | Cable plugged in |
|---|---|
| ![Power board header](../photos/06-internal-power-cable/power-board-header.jpg) | ![Cable plugged into the power board](../photos/06-internal-power-cable/power-board-header-plugged.jpg) |

## Internal header to the external bus port (2026-12-16)

Unpowered readings from each pin of the internal power header to the pins of the **right-hand** 6-pin Bambu bus port on the back of the same power board (as seen in the rear photos below). Every pair not listed read open (OL). Bus port pins follow the [bus reference](../../bus/README.md#31-six-pin-port-pinout): 1 = 24 V, 2 = GND, 3 and 4 = RS-485, 5 and 6 = buffer PWM. Raw readings: [`../data/06-internal-power-cable/power-board-internal-to-bus-port.csv`](../data/06-internal-power-cable/power-board-internal-to-bus-port.csv).

| Internal pin | Connects to bus port | Evidence | Reading |
|---|---|---|---|
| 4 (+24 V) | **Pin 1 (24 V), directly** | Continuity 2.27 Ω, diode 0.005 V | A plain conductor. There is no diode or switch between them |
| 2 (GND) | **Pin 2 (GND)** | Continuity 7.5 Ω, diode 0.013 V | Ground. Diode mode reads 0.74 V from internal pin 2 to bus pins 4, 5 and 6, as expected for protection diodes on those signal lines |
| 3 (GND) | Pin 2 (GND), through about 30 Ω | 32 Ω, continuity 29.9 Ω, diode 0.054 V | Same as the 20 Ω seen between internal pins 2 and 3. Pin 3 is ground, but through something around 20 to 30 Ω rather than straight copper |
| 1 (unknown) | None | 3.4 MΩ to bus pin 2, about 20 MΩ to pins 4 to 6 | A high-impedance line with no direct path to any bus pin |

Values recorded as "m ohms" are megohms (confirmed).

**Bus pin 1.** On this board, bus pin 1 is hard-wired to the +24 V pin of the internal power cable, which feeds the mainboard. The bus reference notes pin 1 as open on an externally powered AMS 2 Pro. If both are right, the break is on the printer side or somewhere off this board, not on the power board. The power board also has a DC barrel jack between its two bus ports. Unpowered, the barrel jack center pin reads **open** to internal pin 4 (2026-12-16). Tracing the P30 MOSFET (below) showed why: the DC jack goes through the P30 to internal pin 1, a separate wire, not onto the bus 24 V line. So on the power board, the DC jack's 24 V never reaches bus pin 1. Any connection between the two supplies happens on the mainboard.

**The two bus ports are not a pass-through.** Continuity from the left-hand 6-pin port to the right-hand one shows only the ground pin connected (2026-12-16, unpowered). 24 V (pin 1), RS-485 (3 and 4) and the buffer PWM (5 and 6) are not wired straight across. Only the right-hand port's pin 1 is hard-wired to the internal 24 V rail. So the board actively feeds the second port, probably switching 24 V to it and repeating or switching the RS-485 lines, rather than paralleling the two ports. The bus reference says a second daisy-chained AMS answers through the first one. That fits a board that relays the bus instead of just paralleling it.

| Rear of the power board | Close-up of the ports |
|---|---|
| ![Power board rear](../photos/06-internal-power-cable/power-board-rear-ports.jpg) | ![Ports close-up](../photos/06-internal-power-cable/power-board-rear-ports-closeup.jpg) |

The board is silkscreened **A00249-06**. It carries two 6-pin bus ports and a DC barrel jack. These are the AMS's external-facing ports, the ones the bus cables plug into from outside. Neither 6-pin port has a visible marking. "Right-hand" in this note means right as seen from outside, as in this photo:

![External-facing ports](../photos/06-internal-power-cable/power-board-external-ports.jpg)

The internal-facing side of the same board, as seen from inside the AMS:

![Internal-facing side of the power board](../photos/06-internal-power-cable/power-board-internal-side.jpg)

From left to right it has the 4-pin power header with the internal power cable plugged in, a wide flat connector (probably the internal bus to the mainboard), two small white connectors, and the through-hole pins of the external ports. Parts visible on this side include a resistor marked R010 (10 mΩ, a typical current-sense shunt on the 24 V path), an 8-pin IC at the top right, and several small SOT-23 type parts that could be the MOSFETs switching the DC jack and the second port. The 8-pin IC is marked **358A** over **26** (read 2026-12-16). That marking most likely means an LM358A-type dual op-amp (an inference from the marking, not a matched datasheet), with 26 probably a date or lot code. A plausible role is amplifying the voltage across the R010 shunt to measure current, but that isn't traced yet. The small parts are not identified yet.

Close-ups (2026-12-16):

| 358A op-amp | P30 H IC | R010 shunt |
|---|---|---|
| ![358A](../photos/06-internal-power-cable/power-board-358a-ic.jpg) | ![P30 H](../photos/06-internal-power-cable/power-board-p30h-ic.jpg) | ![R010](../photos/06-internal-power-cable/power-board-r010-shunt.jpg) |

| 4-pin header pins | SOT-23 parts | Traces |
|---|---|---|
| ![Header pins](../photos/06-internal-power-cable/power-board-header-pins.jpg) | ![SOT-23 parts](../photos/06-internal-power-cable/power-board-sot23-parts.jpg) | ![Traces](../photos/06-internal-power-cable/power-board-traces.jpg) |

A small IC marked **P30** (plus a lot character and a pin-1 dot) sits beside the 4-pin power header. The sharper photo shows a DFN package with one large tab and a row of four small pads along one edge. That's the usual power-MOSFET footprint (source, source, source, gate, with the drain on the tab). The "P" may stand for P-channel. That fits a high-side switch on the 24 V path, which would explain why the DC jack reads open to the rail when the board is unpowered. The exact part isn't matched yet.

![P30 close-up](../photos/06-internal-power-cable/power-board-p30-closeup.jpg)

To confirm it, power off and use diode mode. A MOSFET's body diode reads about 0.5 to 0.7 V from the four-pad side (source) to the tab (drain) one way, and open the other way. Then check which of those pads connects to the DC jack center pin and which to internal pin 4.

**Result (2026-12-16, diode mode to the DC jack center pin, unpowered).** "Bottom" is the row of four small pads, counted left to right as photographed; "top" is the large tab.

| P30 pad | To DC jack center | Reading |
|---|---|---|
| Bottom 1 | Drifts from 1.3 V down to 0.05 V and bounces | Not a direct connection. A capacitive load charging, as a MOSFET gate and its gate network would look |
| Bottom 2 | 0.0055 V | Connected |
| Bottom 3 | 0.01 V | Connected |
| Bottom 4 | 0.0055 V | Connected |
| Top tab | Open | Not connected |

So three of the four small pads are tied to the DC jack center pin. Those are the source, and the odd pad is the gate. The tab (drain) is isolated from the jack. That makes the P30 a MOSFET with its source on the DC jack and, presumably, its drain on the 24 V rail, which would be the switch that lets external power onto the rail. If it is P-channel as the marking suggests, its body diode points from the rail to the jack. Power from the jack is then blocked until the FET turns on, which matches the jack reading open to internal pin 4. **Where the drain goes (2026-12-16, continuity).** The P30's tab does **not** connect to internal pin 4. It beeps to **internal pin 1**. So the DC jack doesn't feed the bus rail at all. It has its own wire to the mainboard:

```
DC jack center ──► P30 MOSFET (source → drain) ──► internal pin 1 ──► mainboard pin 4
Bus port pin 1 ───────────── hard-wired ─────────► internal pin 4 ──► mainboard pin 1
DC jack sleeve / bus pin 2 ──────────────────────► internal pins 2, 3 (ground) ──► mainboard pins 3, 2
```

That also answers the bus pin 1 question for this board. The DC jack's 24 V never touches bus pin 1 on the power board. The two supplies only meet, if at all, on the mainboard. Still to confirm with power applied: with a supply in the DC jack, internal pin 1 should read about 24 V.

**Bus-only readings against the DC jack sleeve (2026-12-16, no DC adapter connected).** The sleeve is ground: pins 2 and 3 read 0 V against it, and pin 4 reads +23.86 V (or −23.84 V with the leads swapped), the same either way. Pin 1 doesn't agree with itself: −0.03 V in one run, 29.83 V the other way round in the next (that is, pin 1 at about −29.8 V). The same goes for an earlier pin 1 to pin 2 reading of 29.74 V. With nothing in the DC jack, the P30 is off and pin 1 isn't driven, so it floats, and a floating node reads whatever the meter and stray leakage make of it. That fits the model, but it isn't a measurement of anything on pin 1. The size of the −30 V reading is still unexplained. It may be leakage from a gate-drive or charge-pump node near the P30, but that's untested.

## Crimp terminal

Bambu's terminals are **tin-plated** (by inspection, 2026-12-09). The housing takes Micro-Fit 3.0 female crimp terminals from the Molex 43030 series.

| Part | Plating | Wire | Insulation OD max | Use |
|---|---|---|---|---|
| **43030-0007** | Tin, 1.0 µm (40 µin) | 20 to 24 AWG | 1.85 mm | **Match for this cable** |
| 43030-0002 | Gold 0.38 µm (15 µin) on the contact, tin on the crimp | 20 to 24 AWG | 1.85 mm | Gold alternative |

Both cover the cable's 24 AWG UL 1007 wire. Don't mate a gold terminal with a tin one, because mixed platings corrode faster at the contact. The header on the board is presumably tin too, so 43030-0007 is the one to use for a replacement or a breakout lead.

Sources: [Octopart, 43030-0007](https://octopart.com/part/molex/43030-0007); [RS 233-3009 (43030-0007)](https://uk.rs-online.com/web/p/crimp-contacts/2333009); [Octopart, 43030-0002](https://octopart.com/part/molex/43030-0002); [RS 670-1853 (43030-0002)](https://uk.rs-online.com/web/p/crimp-contacts/6701853); [Molex 43030 series](https://www.molex.com/en-us/products/series-chart/43030).

## Wire

The jacket print reads **AWM 1007 24AWG 80°C 300V VW-1 CR**: UL style 1007 hookup wire, 24 AWG, rated 80 °C and 300 V, passing the VW-1 flame test, with CSA ("CR") marking. All four conductors are the same black wire.

| Print, gauge and rating | Print, voltage and flame rating |
|---|---|
| ![1007 24AWG 80°C](../photos/06-internal-power-cable/IMG_0796.jpg) | ![300V VW-1 CR](../photos/06-internal-power-cable/IMG_0797.jpg) |

An earlier estimate from the photos, scaling the wire width against the 3.00 mm connector pitch in IMG_0786, came out at 1.6 to 1.8 mm outside diameter and suggested 20 to 22 AWG. The print supersedes it: perspective made the wires look thicker than they are.

## Photos

| Mating face | Side, with latch | Terminals, close up |
|---|---|---|
| ![Mating face](../photos/06-internal-power-cable/IMG_0785.jpg) | ![Side view](../photos/06-internal-power-cable/IMG_0786.jpg) | ![Terminal close-up](../photos/06-internal-power-cable/IMG_0788.jpg) |

| Edge-on, panel ears | Back, latch and wire print |
|---|---|
| ![Edge-on](../photos/06-internal-power-cable/IMG_0787.jpg) | ![Back view](../photos/06-internal-power-cable/IMG_0789.jpg) |

## Still to capture

- Which physical side pin 1 is on, marked on the power board header photo.
- Internal pin 1 with a supply in the DC jack (expected about 24 V), and how the mainboard combines the two feeds.
- Whether the AMS was on its own supply or bus-powered during the 2026-12-16 readings.
- Whether either 6-pin port is marked, and whether it matters which one the cable from the printer goes into.
- Bus pin 1 voltage with the AMS powered only from the DC jack (bus cable unplugged).
- P30 tab to internal pin 4 (expected direct), and the jack sleeve to ground.
- The internal bus cable from the power board to the mainboard: connector, wire and pin roles.
- Cable length.
- Which cavity is circuit 1 on the housing.
