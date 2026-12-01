#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
"""usage: meterlog.py out.csv seconds -> logs every meter reading with wall-clock time"""
import json,socket,time,csv,sys
def rd():
    s=socket.create_connection(("127.0.0.1",9741),timeout=5); s.sendall(b'{"id":1,"op":"get_reading"}\n')
    b=b""
    while not b.endswith(b"\n"):
        c=s.recv(65536)
        if not c: break
        b+=c
    s.close(); r=json.loads(b)["result"]["reading"]; c=r["channels"][0]; return r["t_ms"],c["value"],c["overload"]
out,secs=sys.argv[1],float(sys.argv[2]); t0=time.time(); rows=[]
while time.time()-t0<secs:
    rows.append((round(time.time()-t0,3),)+rd()); time.sleep(0.05)
csv.writer(open(out,'w',newline='')).writerows([("t_s","meter_t_ms","VDC","overload")]+rows)
