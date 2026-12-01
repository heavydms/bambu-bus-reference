#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
"""usage: log.py MODE "pins" [note]
Switches the meter to MODE through RustyMeter's agent socket, waits until the old mode's
readings flush out, collects the fresh readings for a window, and appends the median to pinout.csv.
"""
import json, socket, sys, time, csv, os, statistics, datetime

def req(**kw):
    s = socket.create_connection(("127.0.0.1", 9741), timeout=5)
    s.sendall((json.dumps({"id": 1, **kw}) + "\n").encode())
    buf = b""
    while not buf.endswith(b"\n"):
        c = s.recv(65536)
        if not c: break
        buf += c
    s.close()
    r = json.loads(buf)
    if not r.get("ok"): sys.exit("error: " + str(r.get("error")))
    return r["result"]

def reading():
    ch = req(op="get_reading")["reading"]["channels"][0]
    return ch["value"], ch["unit"], ch["overload"]

# seconds of fresh data to collect per mode (the meter updates slowly on high ranges and in Cap)
WINDOW = {"Cap": 10.0, "Res": 6.0, "Fres": 6.0, "Diod": 5.0}
mode, label = sys.argv[1], sys.argv[2]
note = sys.argv[3] if len(sys.argv) > 3 else ""

before = reading()[0]
# The meter can drop a CONF while it is busy; RustyMeter re-syncs its mode from the
# meter's FUNC? reply every ~0.5 s, so confirm the switch held and resend if not.
for attempt in range(4):
    req(op="set_mode", mode=mode)
    time.sleep(2.0)
    if req(op="get_session")["mode"] == mode:
        time.sleep(1.0)
        if req(op="get_session")["mode"] == mode:
            break
else:
    sys.exit(f"{label}: meter would not switch to {mode}")
# flush: the first ~1 s still carries the old mode's value, then 0.0 while it ranges
t0 = time.time()
while time.time() - t0 < 8:
    v, unit, ovl = reading()
    if v != before and (v != 0.0 or ovl):
        break
    time.sleep(0.25)
if v == before and not ovl:
    sys.exit(f"{label} {mode}: readings look frozen (still {before}); reconnect the meter in RustyMeter")
# collect fresh values, keeping each distinct update once
vals, last, ovl_any = [], None, False
t1 = time.time()
while time.time() - t1 < WINDOW.get(mode, 3.0):
    v, unit, ovl = reading()
    if v != last:
        vals.append(v); last = v
    ovl_any = ovl_any or ovl
    time.sleep(0.25)
vals = vals[len(vals) // 2:]  # keep the settled second half; early updates can still be settling
v = statistics.median(vals)
spread = max(vals) - min(vals)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pinout.csv")
new = not os.path.exists(path)
with open(path, "a", newline="") as f:
    w = csv.writer(f)
    if new: w.writerow(["time", "pins", "mode", "value", "unit", "overload", "updates", "spread", "note"])
    w.writerow([datetime.datetime.now().isoformat(timespec="seconds"), label, mode, f"{v:.6g}", unit, ovl_any, len(vals), f"{spread:.3g}", note])
print(f"{label} {mode}: {'OL' if ovl_any else f'{v:.6g}'} {unit} ({len(vals)} updates, spread {spread:.3g})")
