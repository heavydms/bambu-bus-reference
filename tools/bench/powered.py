#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
"""usage: powered.py "red-black" [seconds] -> records DC volts during a power-on, logs settled value to pinout.csv"""
import json,socket,time,csv,sys,datetime,statistics
def rd():
    s=socket.create_connection(("127.0.0.1",9741),timeout=5); s.sendall(b'{"id":1,"op":"get_reading"}\n')
    b=b""
    while not b.endswith(b"\n"):
        c=s.recv(65536)
        if not c: break
        b+=c
    s.close(); c=json.loads(b)["result"]["reading"]["channels"][0]; return c["value"],c["overload"]
label=sys.argv[1]; secs=float(sys.argv[2]) if len(sys.argv)>2 else 15
red,black=label.split("-")
vals=[];t0=time.time()
while time.time()-t0<secs:
    v,o=rd(); vals.append((round(time.time()-t0,2),v,o)); time.sleep(0.1)
uniq=[];last=None
for t,v,o in vals:
    if v!=last: uniq.append((t,round(v,4))); last=v
tail=[v for t,v,o in vals if t>secs*0.6]
settled=statistics.median(tail)
fn=f"powered_{red}-{black}.csv"
csv.writer(open(fn,'w',newline='')).writerows([("t_s","VDC","overload")]+vals)
csv.writer(open('pinout.csv','a',newline='')).writerow([datetime.datetime.now().isoformat(timespec='seconds'),f"{red}-{black}",'Vdc',f'{settled:.4g}','VDC',any(o for *_,o in vals),len(uniq),f'{max(tail)-min(tail):.3g}',f'POWERED, red on pin {red}, black on pin {black}; settled value; trace in {fn}'])
print("settled",round(settled,4),"V | updates:",uniq)
