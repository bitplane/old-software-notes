#!/bin/sh
# start-vm.sh: boot the Windows 98 machine that has My Pattern Designer installed. No window, no network.
#   WORK   work folder (default: $HOME/tmp/oc-try-my-pattern-designer). Needs WORK/vm/disk.qcow2
#   XFER   folder the guest sees as a read-only second disk D: (default WORK/xfer)
W=${WORK:-$HOME/tmp/oc-try-my-pattern-designer}; X=${XFER:-$W/xfer}
if [ -s "$W/vm/qemu.pid" ] && grep -aq "vm/disk.qcow2" "/proc/$(cat "$W/vm/qemu.pid")/cmdline" 2>/dev/null; then
  echo "already running, pid $(cat "$W/vm/qemu.pid")"; exit 0; fi
# accel=tcg on purpose: with KVM this Windows 98 fails with a "missing export SHLWAPI.DLL" box at every boot.
nohup qemu-system-i386 -name mpd -machine pc,accel=tcg,usb=off -cpu pentium2 -m 256 -nic none -vga cirrus -display none \
  -rtc base=2007-01-15T12:00:00 -drive file="$W/vm/disk.qcow2",format=qcow2,if=ide,index=0 \
  -drive file=fat:ro:"$X",format=raw,if=ide,index=1,snapshot=on \
  -sandbox on,obsolete=deny,elevateprivileges=deny,spawn=deny,resourcecontrol=deny \
  -monitor unix:"$W/vm/mon.sock",server,nowait -pidfile "$W/vm/qemu.pid" > "$W/vm/qemu.log" 2>&1 &
sleep 2; echo "started, pid $(cat "$W/vm/qemu.pid")"
