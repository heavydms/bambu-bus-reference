# Bambu Lab reverse-engineering reference

Measured, sourced notes on Bambu Lab printers and the AMS: the bus between them, and the hardware inside.
The X2D printer and the AMS 2 Pro are the measured case. Written for people building their own
AMS-compatible hardware, bus tools or repairs.

> Formerly `bambu-bus-reference`. The bus reference is unchanged; it now lives in [`bus/`](bus/README.md).

## What's here

| Section | What it covers | Start here |
|---|---|---|
| **Bus protocol** | The RS-485 bus between printer and AMS: 6-pin port pinout, levels, framing and CRCs, addresses, message types, load/unload/boot sequences, the buffer PWM on pins 5/6, authentication (that it exists, not how to defeat it), a bench bridge, open questions | [`bus/README.md`](bus/README.md) |
| **AMS 2 Pro hardware** | Part-by-part teardown: support shafts, feeder gear train, feeder motor cable pinout (powered), filament sensor, slot LED, internal power and bus cables, mainboard chips, RFID reader and antenna; measurements, photos, raw meter logs | [`ams2-pro/README.md`](ams2-pro/README.md) |
| **Firmware** | ESP32-S3 transparent RS-485 bridge and live frame parser used for every bus capture | [`firmware/bus_parse/`](firmware/bus_parse/bus_parse.ino) |
| **Tools** | Capture, logging and figure scripts, split by section | [`tools/`](#tools) |

Planned sections, as the work is written up: the printer side (X2D ports and accessories) and other AMS
models. Each gets its own top-level folder laid out like `ams2-pro/`.

## Repository layout

```
README.md                  this page: scope, disclaimer, provenance tags, license
NOTICE, LICENSE, LICENSE-docs
bus/
  README.md                the bus reference (12 sections, sources in section 12)
  img/                     figures rendered from logic-analyzer and log captures
  charts/                  interactive buffer-duty chart
ams2-pro/
  README.md                subsystems, parts catalog, key findings, sources
  parts/                   one note per part
  photos/  img/  data/     published photos, figures, raw meter logs
  measurements.csv         one row per mechanical measurement
  photos.csv               one row per photo, published or not
firmware/
  bus_parse/               ESP32-S3 (XIAO) bridge + parser (GPL-3.0, ported from Bambu-Bus AMCU-v2)
tools/
  bus/                     bridge log merger, sigrok capture loop, figure renderer, HTML page builder
  ams2-pro/                figure renderers; bench/ = meter and analyzer scripts
  check_publish.py         pre-publish scan for image metadata and identifying strings
```

## Disclaimer

- **Unofficial.** Everything here is reverse-engineered from the author's own hardware plus published
  community work. It is **not affiliated with, authorized by or endorsed by Bambu Lab.** "Bambu Lab", "AMS",
  "X2D" and related names belong to their owners and are used here only to identify the hardware.
- **It may be wrong, and it may change.** Readings come from one set of units with hobby-grade instruments.
  Bambu can change hardware and firmware between revisions. Open items are marked as such.
- **Use at your own risk.** Wiring into the bus or probing a powered AMS can damage the printer, the AMS or your
  own equipment, and may affect your warranty. Bus pin 1 carries 24 V on the printer side; the feeder motor
  pins carry about 10 V. Power everything off before plugging, unplugging or moving probes.
- **Not a guide to defeating Bambu's authentication.** The bus carries a certificate and signed-challenge
  exchange. This repository describes that it exists and when it runs. It contains no keys, no certificate
  data and no method to bypass it, and none will be added.

## Provenance tags

Every claim carries a tag, in both sections:

- **[Published: source]**: a published source states it, linked where it's used and listed in that section's
  sources ([bus section 12](bus/README.md#12-sources), [AMS 2 Pro sources](ams2-pro/README.md#sources)).
- **[Measured: date]**: comes only from the author's own captures or measurements.
- Both tags: a published claim confirmed on this hardware.
- **New**: not found in any published source in a targeted search (date given). That is absence of evidence,
  not proof; corrections welcome.

## What is never published

So that nothing here identifies a person or a specific unit, the repository leaves out, on purpose:

- device serial numbers, the AMS device ID carried on the bus, tag UIDs and tray UIDs;
- certificate, signature, key or other authentication bytes, and anything about capturing or replaying them;
- raw bus captures (they contain the two items above), network addresses and account details;
- photo metadata (EXIF, GPS, maker notes), and any photo that shows a serial label or a computer screen;
- third-party material whose license doesn't allow it (it is linked instead).

[`tools/check_publish.py`](tools/check_publish.py) checks the tree for image metadata, network and hardware
addresses, home-directory paths, and any extra strings listed in a local, untracked `.publish-denylist` file.
Run it before every push.

## Tools

| Path | What |
|---|---|
| [`tools/bus/benchlog2.py`](tools/bus/benchlog2.py) | Merges two bridge boards' USB logs into one timestamped log |
| [`tools/bus/rawcap_unoq.sh`](tools/bus/rawcap_unoq.sh) | sigrok capture loop for an FX2 logic analyzer (8 MS/s, `.sr` chunks) |
| [`tools/bus/mkfigs.py`](tools/bus/mkfigs.py) | Renders the bus figures from decoded captures |
| [`tools/bus/build_page.py`](tools/bus/build_page.py) | Builds a standalone HTML page from `bus/README.md` (needs pandoc) |
| [`tools/ams2-pro/mkfigs_teardown.py`](tools/ams2-pro/mkfigs_teardown.py) | Renders the feeder connector figures (needs numpy and matplotlib) |
| [`tools/ams2-pro/mkfig_power_cable.py`](tools/ams2-pro/mkfig_power_cable.py) | Renders the internal power cable pin map |
| [`tools/ams2-pro/mkfig_fm17580_pins.py`](tools/ams2-pro/mkfig_fm17580_pins.py) | Labels the RFID reader's pins on the board photo |
| [`tools/ams2-pro/bench/`](tools/ams2-pro/bench/) | Meter (OWON XDM1041 via RustyMeter's agent socket) sweeps and recorders, analyzer channel check |
| [`tools/check_publish.py`](tools/check_publish.py) | Pre-publish privacy scan |

## License

Code (`firmware/`, `tools/`) is GPL-3.0 ([LICENSE](LICENSE)). Everything else, including the notes, photos,
figures, charts, CSVs and raw meter logs, is CC BY 4.0 ([LICENSE-docs](LICENSE-docs)): reuse it freely,
crediting "bambu-reference by heavydms" with a link here. The frame parser in `bus_parse.ino` is ported from
[Bambu-Research-Group/Bambu-Bus](https://github.com/Bambu-Research-Group/Bambu-Bus) AMCU-v2 (GPL-3.0) and
modified; see [NOTICE](NOTICE).
