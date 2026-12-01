# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
"""Render the teardown figures for the feeder board 9-pin connector (part 05).

Usage: python tools/mkfigs_teardown.py teardown/data/05-feeder-board-9pin-pinout teardown/img
Reads the sigrok .sr captures (1 MS/s, 8 channels, unitsize 1) and the meter CSV logs.
"""
import csv, os, re, sys, zipfile
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

D, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SRC = "Source: AMS 2 Pro feeder board bench capture, 2026-11-29"
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "figure.dpi": 140, "savefig.bbox": "tight", "axes.titleweight": "bold"})
BLUE, ORANGE, AQUA, VIOLET, GRAY, RED = "#2a78d6", "#eb6834", "#1baf7a", "#6250d6", "#898781", "#d64545"


def foot(fig, y=-0.01, extra=""):
    fig.text(0.01, y, SRC + extra, fontsize=7, color=GRAY, ha="left", va="top")


def load_sr(path):
    """Return (samplerate, uint8 array of samples) from a sigrok session file."""
    z = zipfile.ZipFile(path)
    meta = z.read("metadata").decode()
    rate = float(re.search(r"samplerate=([\d.]+) MHz", meta).group(1)) * 1e6
    chunks = sorted((n for n in z.namelist() if n.startswith("logic-1-")), key=lambda n: int(n.rsplit("-", 1)[1]))
    return rate, np.frombuffer(b"".join(z.read(n) for n in chunks), dtype=np.uint8)


def bit(samples, ch):
    return ((samples >> ch) & 1).astype(np.uint8)


def meter_csv(name, tcol="t_s"):
    rows = list(csv.DictReader(open(os.path.join(D, "meter", name))))
    return np.array([float(r[tcol]) for r in rows]), np.array([float(r["VDC"]) for r in rows])


def save(fig, name):
    fig.savefig(os.path.join(OUT, name)); plt.close(fig); print("wrote", name)


# ---------- 1. connector map ----------
PINS = [("1", "3.3 V\nsupply", BLUE), ("2", "Filament\nsensor\n(analog)", AQUA), ("3", "GND", GRAY),
        ("4", "LED A\n(100 Hz\nPWM)", ORANGE), ("5", "LED B\n(100 Hz\nPWM)", VIOLET),
        ("6", "~5 V\nsupply", BLUE), ("7", "GND", GRAY), ("8", "Motor\n(10.3 V\nidle)", RED),
        ("9", "Motor\n(10.3 V\nidle)", RED)]
fig, ax = plt.subplots(figsize=(12, 2.8)); ax.set_axis_off()
ax.add_patch(FancyBboxPatch((-0.3, 0.35), 9.0, 0.9, boxstyle="round,pad=0.05", fc="#f4f2ee", ec=GRAY))
for i, (n, label, c) in enumerate(PINS):
    ax.add_patch(FancyBboxPatch((i - 0.12, 0.6), 0.44, 0.44, boxstyle="round,pad=0.02", fc=c, ec="none"))
    ax.text(i + 0.1, 0.82, n, ha="center", va="center", color="white", fontsize=12, weight="bold")
    ax.text(i + 0.1, 0.2, label, ha="center", va="top", fontsize=8)
ax.text(-0.3, 1.45, "Feeder board 9-pin connector (pin 1 nearest the small 2-pin plug)", fontsize=11, weight="bold")
ax.set_xlim(-0.6, 9.0); ax.set_ylim(-0.75, 1.6)
foot(fig, 0.02, ". Voltages vs pin 3 with the AMS powered and idle.")
save(fig, "feeder9_pinmap.png")

# ---------- 2. powered rails at power-on ----------
fig, ax = plt.subplots(figsize=(9, 3.6))
traces = [("powered_1-3.csv", 0.0, "Pin 1 (3.3 V)", BLUE), ("powered_6-2.csv", 0.914, "Pin 6 (~5 V, vs pin 2 + 0.91 V)", AQUA),
          ("powered_8-3.csv", 0.0, "Pin 8 (motor, 10.3 V)", RED), ("powered_9-3.csv", 0.0, "Pin 9 (motor, 10.3 V)", ORANGE),
          ("powered_5-3.csv", 0.0, "Pin 5 (LED B: 0.71 s pulse at power-on)", VIOLET)]
for name, off, label, c in traces:
    rows = list(csv.DictReader(open(os.path.join(D, "meter", name))))
    t = np.array([float(r["t_s"]) for r in rows]); v = np.array([float(r["VDC"]) for r in rows])
    on = np.argmax(np.abs(v - v[0]) > 0.2)          # align each trace to its own power-on step
    if off: v = np.where(np.abs(v) > 3, v + off, v)  # pin 2 offset only applies once the rails are up
    ax.step(t - t[on], v, where="post", color=c, lw=1.6, label=label)
ax.set_xlim(-3, 12); ax.set_xlabel("Seconds from power-on (meter, about 2 readings per second)"); ax.set_ylabel("Volts vs pin 3")
ax.set_title("Connector voltages at power-on"); ax.legend(fontsize=8, frameon=False, loc="center right")
foot(fig, -0.12); save(fig, "feeder9_poweron.png")

# ---------- 3. LED PWM (pin 4 = CH2 in run3) ----------
rate, s = load_sr(os.path.join(D, "logic-analyzer", "run3_1m.sr"))
led_a = bit(s, 2); t = np.arange(len(led_a)) / rate
fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 4.6), gridspec_kw={"height_ratios": [1, 1]})
step = 50000  # 50 ms bins for the overview: fraction of time high
duty = led_a[: len(led_a) // step * step].reshape(-1, step).mean(1)
a1.fill_between(np.arange(len(duty)) * step / rate, duty * 100, step="post", color=ORANGE, lw=0)
a1.set_ylabel("% on (50 ms bins)"); a1.set_title("Pin 4, LED color A: startup blink, then solid")
a1.set_xlabel("Seconds into capture"); a1.set_xlim(10, 60)
z0 = int(40.0 * rate); z1 = z0 + int(0.05 * rate)
a2.step(t[z0:z1] * 1000 - 40000, led_a[z0:z1], where="post", color=ORANGE, lw=1.4)
a2.set_yticks([0, 1], ["low", "high"]); a2.set_xlabel("Milliseconds (zoom at 40 s)")
a2.set_title("Zoom: 1.7 ms pulses every 10 ms (100 Hz, 17% duty)")
fig.tight_layout(); foot(fig, -0.01, ", logic analyzer at 1 MS/s"); save(fig, "feeder9_led_a_pwm.png")

# ---------- 4. LED B bursts during loading (pin 5 = CH3 in run5) ----------
rate, s = load_sr(os.path.join(D, "logic-analyzer", "run5_1m.sr"))
led_a, led_b = bit(s, 2), bit(s, 3)
fig, ax = plt.subplots(figsize=(10, 3.2))
step = 50000
for k, (sig, c, lab) in enumerate([(led_a, ORANGE, "Pin 4, LED A"), (led_b, VIOLET, "Pin 5, LED B")]):
    duty = sig[: len(sig) // step * step].reshape(-1, step).mean(1)
    ax.fill_between(np.arange(len(duty)) * step / rate, k * 1.2 + duty * 4, k * 1.2, step="post", color=c, lw=0, label=lab)
ax.set_yticks([]); ax.set_xlabel("Seconds into capture"); ax.legend(frameon=False, fontsize=8, loc="upper right")
ax.set_title("Filament load: LED B flashes (0.9 ms pulses at 100 Hz, ~0.5 s on / 0.7 s off)")
ax.set_xlim(0, len(led_a) / rate); foot(fig, -0.14, ", logic analyzer at 1 MS/s (50 ms duty bins)")
save(fig, "feeder9_led_b_load.png")

# ---------- 5. filament sensor on pin 2 ----------
t, v = meter_csv("run7_pin2_meter.csv")
fig, ax = plt.subplots(figsize=(9, 3.2))
ax.step(t, v, where="post", color=AQUA, lw=1.6)
ax.axhspan(0.85, 0.95, color=GRAY, alpha=0.12); ax.text(t[-1], 0.93, "empty ~0.91 V", ha="right", fontsize=8, color=GRAY)
ax.axhspan(0.30, 0.40, color=AQUA, alpha=0.12); ax.text(t[-1], 0.38, "filament ~0.35 V", ha="right", fontsize=8, color=AQUA)
ax.set_xlabel("Seconds"); ax.set_ylabel("Pin 2 vs pin 3 (V)")
ax.set_title("Pin 2, filament-present sensor at the feeder neck (power-on, load, unload)")
foot(fig, -0.14, ", meter only (the logic analyzer disturbs this line)"); save(fig, "feeder9_filament_sensor.png")

# ---------- 6. motor drive during the insert routine (read off the meter screen in a video) ----------
secs = np.arange(0, 54)
volts = np.zeros(54)
for s_, v_ in {11: 4.186, 12: 0.291, 13: -0.425, 14: 2.552, 15: -2.845, 16: 3.618, 17: 2.773,
               25: -0.853, 26: -7.500, 27: -8.125, 28: 3.636, 29: 1.926,
               43: -7.682, 44: -8.446, 45: -8.448, 46: -8.554, 47: -8.552, 48: -0.545}.items():
    volts[s_] = v_
fig, ax = plt.subplots(figsize=(10, 3.4))
ax.bar(secs, volts, width=0.85, color=[ORANGE if x > 0 else BLUE for x in volts])
ax.axhline(0, color=GRAY, lw=0.8)
ax.set_xlabel("Seconds into the insert routine (one meter reading per video second)")
ax.set_ylabel("Pin 8 minus pin 9 (V)")
ax.set_title("Feeder motor during filament insert: short forward jogs, then a ~5 s rewind")
ax.text(14, 5, "seating jogs", ha="center", fontsize=8); ax.text(45.5, -9.6, "rewind / park", ha="center", fontsize=8)
ax.set_ylim(-10.5, 6.5)
foot(fig, -0.14, ". Meter on manual 50 V range; slot motor idle (0 V) about 2/3 of the routine")
save(fig, "feeder9_motor_insert.png")
