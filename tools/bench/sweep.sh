#!/bin/sh
# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
# usage: sweep.sh "1-2" fwd|rev   -> logs every useful unpowered mode for one lead orientation
D="$(dirname "$0")"; P="$1"; O="$2"
if [ "$O" = fwd ]; then MODES="Vdc Res Cont Diod Cap"; else MODES="Res Diod"; fi
if [ "$O" = fwd ]; then RED="${P%-*}"; else RED="${P#*-}"; fi
for m in $MODES; do python3 "$D/log.py" "$m" "$P" "$O, red on pin $RED" || exit 1; done
# park the meter in DC volts so it doesn't charge the board while the leads are moved
[ "$O" = rev ] && "$D/rm.sh" '"op":"set_mode","mode":"Vdc"' >/dev/null 2>&1 || true
