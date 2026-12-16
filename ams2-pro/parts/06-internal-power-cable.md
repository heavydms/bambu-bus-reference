# 06 · Internal power cable

Logged 2026-12-09 (photos taken 2026-12-08). A short 4-wire cable inside the AMS that carries power between two internal boards. Which two boards it joins hasn't been logged yet (see "Still to capture").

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

| End A pin | End B pin |
|---|---|
| 1 | 4 |
| 2 | 3 |
| 3 | 2 |
| 4 | 1 |

In short, pin N on one end is pin 5 − N on the other. When probing, name each conductor by the board it's on and its pin there, not just "pin 1".

![End-to-end pin map](../img/power_cable_pinmap.png)

Pin numbers are Molex's circuit numbers for the 43645 housing. Which physical cavity is circuit 1 hasn't been marked on a photo yet.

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

- Which two boards the cable joins (power board and mainboard is the likely pair, from Bambu's description of the power board passing power to the mainboard, but not confirmed).
- Which conductor carries supply and which is ground, with the voltage on each when powered.
- Cable length.
- Which cavity is circuit 1 on the housing.
