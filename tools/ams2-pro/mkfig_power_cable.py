# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms.
"""Render the end-to-end pin map of the internal power cable (part 06).

Usage: python tools/ams2-pro/mkfig_power_cable.py ams2-pro/img
"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, AQUA, VIOLET, GRAY = "#2a78d6", "#eb6834", "#1baf7a", "#6250d6", "#898781"
COLORS = [BLUE, ORANGE, AQUA, VIOLET]

fig, ax = plt.subplots(figsize=(7.2, 3.4), dpi=140)
ax.set_xlim(0, 10); ax.set_ylim(-0.6, 5.2); ax.axis("off")
for x, label in ((0.6, "End A"), (8.4, "End B")):
    ax.add_patch(FancyBboxPatch((x, 0.4), 1.0, 4.2, boxstyle="round,pad=0.05", fc="#222", ec="#000"))
    ax.text(x + 0.5, 4.85, label, ha="center", fontweight="bold")
for i, pin in enumerate((1, 2, 3, 4)):
    y = 4.0 - i * 1.0
    other = 5 - pin
    ax.text(1.1, y, str(pin), ha="center", va="center", color="white", fontweight="bold")
    ax.text(8.9, y, str(other), ha="center", va="center", color="white", fontweight="bold")
    ax.plot([1.65, 8.35], [y, y], color=COLORS[i], lw=3, solid_capstyle="round")
    ax.text(5.0, y + 0.18, f"pin {pin}  →  pin {other}", ha="center", va="bottom", fontsize=9, color=COLORS[i])
ax.text(5.0, -0.35, "Molex 43645-0400 (Micro-Fit 3.0, 1x4 receptacle) on both ends. Wires run straight across,\n"
        "so the pin numbers mirror: pin N on one end is pin 5−N on the other.",
        ha="center", va="top", fontsize=8, color=GRAY)
ax.set_title("AMS 2 Pro internal power cable: end-to-end pin map", fontweight="bold")
fig.savefig(os.path.join(OUT, "power_cable_pinmap.png"), bbox_inches="tight")
