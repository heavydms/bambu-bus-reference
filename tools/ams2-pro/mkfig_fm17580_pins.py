# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms.
"""Label the FM17580 pins on the published close-up photo (part 08).

Pin names are from Fudan's FM17580 datasheet v1.0, figure 2-1 (top view), rotated so that pin 1 sits
at the package's dot. The pads were not probed.

Usage: python tools/ams2-pro/mkfig_fm17580_pins.py ams2-pro/img
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO = os.path.join(HERE, "..", "..", "ams2-pro", "photos", "08-mainboard-rfid", "fm17580-rfid-reader.jpg")
BLUE, ORANGE, GRAY = "#2a78d6", "#eb6834", "#6b6a65"
HOST = {"NSS", "SCK", "MOSI", "MISO", "IRQ", "NPD"}
RF = {"TX1", "TX2", "RX"}

# Pad centers in photo pixels: position along the edge, then the edge's fixed coordinate.
COLS = [544, 612, 680, 749, 818, 886, 956, 1022]
ROWS_L = [352, 420, 486, 552, 622, 690, 760, 828]
ROWS_R = [360, 428, 496, 562, 632, 700, 768, 836]
LEFT = ["NC", "PVDD", "NC", "DVSS", "PVSS", "NPD", "NC", "TOUT"]            # pins 1-8, top to bottom
BOTTOM = ["NC", "TVSS", "TX1", "TVDD", "TX2", "TVSS", "AVDD", "VMID"]       # pins 9-16, left to right
RIGHT = ["RX", "AVSS", "AUX", "NC", "OSCIN", "OSCOUT", "IRQ", "NSS"]        # pins 17-24, bottom to top
TOP = ["D1", "D2", "D3", "D4", "SCK", "MOSI", "MISO", "NC"]                 # pins 25-32, right to left

pins = [(1 + i, n, (398, ROWS_L[i]), "left") for i, n in enumerate(LEFT)]
pins += [(9 + i, n, (COLS[i], 980), "bottom") for i, n in enumerate(BOTTOM)]
pins += [(17 + i, n, (1172, ROWS_R[7 - i]), "right") for i, n in enumerate(RIGHT)]
pins += [(25 + i, n, (COLS[7 - i], 204), "top") for i, n in enumerate(TOP)]

X0, X1, Y0, Y1 = 130, 1440, 20, 1180
fig, ax = plt.subplots(figsize=(8.6, 7.8), dpi=140)
ax.imshow(plt.imread(PHOTO), interpolation="bilinear")
ax.set_xlim(X0 - 230, X1 + 230); ax.set_ylim(Y1 + 200, Y0 - 200); ax.axis("off")
ax.images[0].set_clip_path(plt.Rectangle((X0, Y0), X1 - X0, Y1 - Y0, transform=ax.transData))
for num, name, (x, y), side in pins:
    color = BLUE if name in HOST else ORANGE if name in RF else GRAY
    lw, weight = (1.6, "bold") if color != GRAY else (0.7, "normal")
    end = {"left": (X0 - 10, y), "right": (X1 + 10, y), "top": (x, Y0 - 10), "bottom": (x, Y1 + 10)}[side]
    ha, va = {"left": ("right", "center"), "right": ("left", "center"),
              "top": ("center", "bottom"), "bottom": ("center", "top")}[side]
    ax.plot([x, end[0]], [y, end[1]], color=color, lw=lw)
    ax.plot(x, y, "o", mfc="none", mec=color, ms=6, mew=lw)
    ax.text(*end, f" {num} {name} ", ha=ha, va=va, color=color, fontsize=9, fontweight=weight,
            rotation=0 if side in ("left", "right") else 90)
ax.set_title("FM17580 RFID reader on the AMS 2 Pro mainboard\n"
             "blue = host side (SPI, IRQ, reset), orange = antenna side; names from the datasheet, not probed",
             fontsize=10)
fig.savefig(os.path.join(OUT, "fm17580_pinmap.png"), bbox_inches="tight")
