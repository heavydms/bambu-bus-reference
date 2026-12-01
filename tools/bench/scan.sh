#!/bin/sh
# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
# Snapshot all 8 analyzer channels; prints which are LOW (pulled to ground) vs high
cd "$(dirname "$0")"
sigrok-cli -d fx2lafw --config samplerate=100k --samples 50000 -O bits:width=0 2>/dev/null | python3 -c "
import sys
st={}
for l in sys.stdin:
    if ':' in l:
        n,b=l.split(':',1); b=b.strip().replace(' ','')
        if b: st[n.strip()]=('LOW' if b.count('0')>len(b)/2 else 'high') + (' (toggling)' if '0' in b and '1' in b else '')
print(' '.join(f'{k}={v}' for k,v in st.items()))
"
