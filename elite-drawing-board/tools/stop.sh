#!/bin/bash
# stop.sh [all]  - end our sandbox (and everything in it); "all" also ends our X server. By process id only.
source "$(dirname "$(readlink -f "$0")")/env.sh"
p=$(cat "$W/logs/sandbox.pid" 2>/dev/null)
if [ -n "$p" ] && grep -q sandbox "/proc/$p/cmdline" 2>/dev/null; then kill "$p"; sleep 1; fi
if [ "${1-}" = all ]; then
  p=$(cat "$W/logs/openbox.pid" 2>/dev/null); if [ -n "$p" ] && grep -q openbox "/proc/$p/cmdline" 2>/dev/null; then kill "$p"; fi
  p=$(cat "$W/logs/xvfb.pid" 2>/dev/null)
  if [ -n "$p" ] && grep -q Xvfb "/proc/$p/cmdline" 2>/dev/null; then kill "$p"; fi
fi
echo stopped
