#!/bin/sh
# SPDX-License-Identifier: GPL-3.0
# Copyright (C) 2026 heavydms. See LICENSE.
# usage: rm.sh '<json request without id>'   e.g. rm.sh '"op":"get_reading"'
printf '{"id":1,%s}\n' "$1" | nc -w 3 127.0.0.1 ${RM_PORT:-9741}
