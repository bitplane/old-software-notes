#!/bin/sh
# start-vm.sh: Windows 98 SE in QEMU with LandDesigner's disc 1 as CD. Run inside tools/box. No window, no network.
#   LD_WORK  work folder   BASE  ready Windows 98 disk (never written)
W=${LD_WORK:-$HOME/work/sierra-landdesigner}
BASE=${BASE:-$(dirname "$W")/oc-try-my-pattern-designer/vm/base.qcow2}
SHOP=${SHOP:?set SHOP to the workshop folder}
mkdir -p "$W/vm" "$W/shots98"
[ -f "$W/vm/disk.qcow2" ] || qemu-img create -q -f qcow2 -b "$BASE" -F qcow2 "$W/vm/disk.qcow2"
[ -S "$W/vm/mon.sock" ] && python3 -I -c 'import socket,sys; socket.socket(socket.AF_UNIX).connect(sys.argv[1])' "$W/vm/mon.sock" 2>/dev/null && { echo "already running"; exit 0; }
# accel=tcg on purpose: with KVM this disk fails with a missing SHLWAPI.DLL export at boot.
setsid "$SHOP/tools/sandbox" --ro "$(dirname "$BASE")" "$W" -- qemu-system-i386 -name ld -machine pc,accel=tcg,usb=off \
  -cpu pentium2 -m 256 -nic none -vga cirrus -display none -rtc base=2001-03-15T12:00:00 \
  -drive file="$W/vm/disk.qcow2",format=qcow2,if=ide,index=0 -drive file=fat:ro:"$W/xfer",format=raw,if=ide,index=1,snapshot=on -drive file="$W/disc/3DLCUSTCD1.ISO",format=raw,media=cdrom,index=2,readonly=on \
  -monitor unix:"$W/vm/mon.sock",server,nowait > "$W/vm/qemu.log" 2>&1 < /dev/null &
echo $! > "$W/vm/sandbox.pid"; sleep 3; cat "$W/vm/qemu.log"; echo "started, pid $(cat "$W/vm/sandbox.pid")"
