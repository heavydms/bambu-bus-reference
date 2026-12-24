# 08 · Mainboard chips and the RFID system

Logged 2026-12-18 to 2026-12-22. The main chips on the mainboard, the RFID reader and its pins, and electrical measurements of one RFID antenna and the signal that drives it.

> **Provenance.** Everything here is [Measured] on one AMS 2 Pro unit on the date given, unless the line carries a [Published] tag. No claim here is marked **New** yet: a prior-art search for the hardware findings is still open (see the [AMS 2 Pro README](../README.md#provenance)).

**There is no separate RFID reader board.** The reader chip is on the mainboard, and each antenna plugs into the mainboard on its own cable (2026-12-18).

## Chips on the mainboard

Read from the package markings (2026-12-18).

| Marking | Part | What it is | Seen |
|---|---|---|---|
| FM17580 / 09B06J1G | Fudan FM17580, QFN-32 | 13.56 MHz contactless reader for ISO/IEC 14443 type A and B, with an SPI host interface [Published: [FM17580 datasheet][fm17580]]. **The RFID reader.** | 1 |
| HR8833MTE / K12M40 | Jiaxing Heroic HR8833MTE, 16-pin TSSOP with exposed pad | Dual H-bridge motor driver, 2.7 to 12 V [Published: [LCSC C128666][hr8833]] | 2 |
| 3PEAK 75176E | 3PEAK TP75176E, SOP-8 | Half-duplex RS-485 transceiver, 3 to 5.5 V, 10 Mbps [Published: [LCSC C94207][tp75176e]] | 2, side by side |
| SA6288 / 6133 | SA6288, TSSOP. Probable match, from the marking alone | A part with this marking is sold as a 3-channel motor gate driver in TSSOP-20 [Published: [distributor listing][sa6288]]. Not confirmed on the board. | 1 |

"Seen" counts the separate chips in the close-ups below. There is no whole-board photo yet, so there may be more.

What drives what hasn't been traced. Two readings fit the parts, **neither confirmed**:

- Two dual H-bridges make four bridges, one for each of the four brushed feeder motors ([part 05](05-feeder-board-9pin-pinout.md)).
- A 3-channel gate driver would suit the brushless motor in the internal hub.

| HR8833MTE | HR8833MTE beside a TP75176E, above the 485 header | Two TP75176E and the SA6288 |
|---|---|---|
| ![HR8833MTE motor driver](../photos/08-mainboard-rfid/hr8833-motor-driver.jpg) | ![HR8833MTE near the 485 header](../photos/08-mainboard-rfid/hr8833-near-485-header.jpg) | ![RS-485 transceivers and SA6288](../photos/08-mainboard-rfid/rs485-transceivers-sa6288.jpg) |

The header silkscreened **485** is at the bottom of the middle photo. Bambu calls the cable from the power board the "485 communication cable" [Published: [mainboard][mainboard]]; its other end is mapped in [part 07](07-internal-bus-cable.md). The round footprint at the top of the same photo is unpopulated.

## FM17580 pins

![FM17580 pin map on the board photo](../img/fm17580_pinmap.png)

Pin names are from figure 2-1 of the datasheet [Published: [FM17580 datasheet][fm17580]]. They were placed on the photo from the package's pin 1 dot. **No pin was probed**, so treat the mapping as the datasheet's, not as a measurement.

| Group | Pins |
|---|---|
| SPI (host) | 24 NSS, 29 SCK, 30 MOSI, 31 MISO. Up to 10 Mbps, or 5 Mbps with PVDD at 1.7 V |
| Other host signals | 23 IRQ, 6 NPD (from the name, probably power-down/reset, active low) |
| Antenna | 11 TX1, 13 TX2, 17 RX, 16 VMID |
| Oscillator | 21 OSCIN, 22 OSCOUT |
| Supplies and grounds | 2 PVDD, 12 TVDD, 15 AVDD; 4 DVSS, 5 PVSS, 10 and 14 TVSS, 18 AVSS |
| Other | 8 TOUT, 19 AUX, 25 to 28 D1 to D4 |
| Not connected | 1, 3, 7, 9, 20, 32 |

## Antennas

- There are two RFID coils [Published: [module intro][intro]], each with its own cable to the mainboard [Published: [mainboard][mainboard]].
- They look identical and sit on two blades. One blade serves slots 1 and 2, the other slots 3 and 4 (2026-12-22). These are trays 0 to 3 on the bus.
- Each is a copper coil in a potted cavity, on a small braided cable with a two-wire connector (2026-12-18). The cable is 150 mm long from the base of the antenna (2026-12-22).
- Only one FM17580 has been seen. Whether it is switched between the two antennas, or there is a second reader, isn't known.

### Antenna impedance (2026-12-19)

One antenna, unplugged, measured at its connector, so cable and coil together. AMS off. tinyVNA calibrated from 1 to 30 MHz at the clip tips, 3 sweeps.

| Quantity | Value | Kind |
|---|---|---|
| Inductance, 1 to about 6 MHz | 2.03 µH (2.02 to 2.04) | measured |
| Resistance at 1 MHz | 0.51 Ω | measured |
| Impedance at 13.56 MHz | 41.2 + j219.8 Ω | measured |
| Apparent inductance at 13.56 MHz | 2.58 µH, raised by the self-resonance | derived |
| Q at 13.56 MHz | 5.3 | derived |
| Parallel self-resonance | 26.85 MHz | measured |
| Capacitance across the coil, cable included | about 17 pF | derived |

**Treat the 41 Ω, and so the Q, as rough.** A separate 100 Ω resistor read 99.4 − j8.2 Ω at 13.56 MHz on the same calibration. Applied to a load this reactive, an error of that size could move the reading by up to about 19 Ω. The inductance and the resonance are much less sensitive to it.

### Board side of the connector (2026-12-19)

Unpowered, antenna unplugged, same calibration, 3 sweeps. It looks like a capacitor of about 26 pF (25.5 to 27 pF from 1 to about 27 MHz; −445 Ω reactance at 13.56 MHz). The resistance was too small to read against the reactance, and one port can't tell series parts from shunt parts.

With this antenna in parallel, the calculated resonance is about 17 MHz, not 13.56 MHz. The board was off, so the match with the reader's drivers running may differ.

## Reader drive during a tag read (2026-12-22)

![Antenna drive at 13.56 MHz](../img/rfid_antenna_drive.png)

Powered, antenna plugged in, one 10X oscilloscope probe on each antenna wire, both grounds on AMS ground. **Probe compensation was not checked**, so treat the voltages as approximate.

| Quantity | Value | Kind |
|---|---|---|
| Carrier | 13.56 MHz, only during reads; nothing at idle | measured |
| Across the antenna | about 20 V peak to peak (a sine fit gives 19.0) | measured (CH1 − CH2) |
| Each wire to ground | 10.7 V and 9.9 V peak to peak, about 175° apart | measured |
| Antenna current | about 45 mA peak, 32 mA RMS | derived, from the impedance above |
| Power in coil and cable | well under 0.1 W | derived |

The two wires swing in opposite directions, so the antenna is driven differentially. Neither wire is ground: don't clip a probe ground to one.

On the bus, the printer starts a read with motion mode 2 and the slot index ([bus section 7.6](../../bus/README.md#76-spool-insert-with-an-rfid-tag)). The tag data comes back in the [0x0211 tray record](../../bus/README.md#65-0x0211-tray-record-151-byte-a-p-reply).

## Data not published

The antenna sweeps and the oscilloscope capture aren't in this repository yet. The tables above are the summary, and the plot is rendered from the capture.

## Still to capture

- A whole-board photo, to count the chips, find the microcontroller and trace the antenna path.
- Confirm the SA6288, and trace which driver feeds which motor.
- Whether both antennas share the one FM17580, and which mainboard connector is which blade.
- The antenna connector's type.
- The 13.56 MHz resistance again with a tighter calibration, and the drive voltage with compensated probes.

[fm17580]: https://datasheet.lcsc.com/datasheet/pdf/27d6e6d402f70300d5d9cce6791ae7da.pdf?productCode=C2895152
[hr8833]: https://www.lcsc.com/product-detail/C128666.html
[tp75176e]: https://www.lcsc.com/product-detail/RS-485-RS-422-ICs_3PEAK_C94207.html
[sa6288]: https://www.ccx-tech.com/Product/17869.html
[intro]: https://wiki.bambulab.com/en/ams-2-pro/manual/intro-and-connection-guide
[mainboard]: https://wiki.bambulab.com/en/ams-2-pro/maintenance/replace-mainboard
