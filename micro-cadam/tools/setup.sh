#!/bin/bash
# setup.sh: unpack the demo and make the two disks. Run once inside tools/box (needs zip, 7z, mtools, qemu).
# C: is a copy of the workshop's Windows 98 disk, used only for its MS-DOS 7.1. D: is made by mkd.sh.
set -e
T=$(dirname "$(readlink -f "$0")"); W=${MCW:-$HOME/work/micro-cadam}; SHOP=${SHOP:-$(readlink -f "$T/../../../../..")}
B=${W98:-$HOME/work/my-pattern-designer/vm/base.qcow2}; export MTOOLS_SKIP_CHECK=1
mkdir -p $W/unpack $W/join $W/un $W/conf $W/hd $W/shots
(cd $W/unpack; 7z x -y $SHOP/programs/micro-cadam/original/gepackt.exe >/dev/null)
n=1; for f in DISK1 DISK2 DISK3; do cp $W/unpack/$f/MCD.ZIP $W/join/mcd.z0$n; n=$((n+1)); done; cp $W/unpack/DISK4/MCD.ZIP $W/join/mcd.zip
(cd $W/join; zip -q -s 0 mcd.zip --out full.zip); (cd $W/un; unzip -q -o $W/join/full.zip)
qemu-img convert -O raw $B $W/hd/w98.img; I=$W/hd/w98.img@@32256; cd $W/conf
mtype -i $I ::/MSDOS.SYS | sed 's/BootGUI=1/BootGUI=0\r\nLogo=0\r\nBootDelay=0/' > MSDOS.SYS
printf '%s\r\n' 'FILES=40' 'BUFFERS=20' 'SHELL=C:\COMMAND.COM C:\ /E:1024 /P' 'DEVICE=C:\MCADAM\DRIVERS\MSMOUSE.SYS /G:MOUSE' 'DEVICE=C:\MCADAM\DRIVERS\IBMVGA12.SYS' 'DEVICE=C:\MCADAM\DRIVERS\EPSON100.SYS' 'DEVICE=C:\MCADAM\DRIVERS\GSSCGI.SYS' 'BREAK=ON' > CONFIG.SYS
printf '%s\r\n' '@ECHO OFF' 'PROMPT=$p$g' 'PATH=C:\;C:\WINDOWS;C:\WINDOWS\COMMAND;C:\MCADAM' 'SET MCADAM= /dMOUSE /c03F8 /s050' 'SET JOURNAL=C:\MCADAM\' 'SET EPSON100=LPT1' 'C:\MCADAM\MSMOUSE.COM' 'CD \MCADAM' > AUTOEXEC.BAT
for f in MSDOS.SYS CONFIG.SYS AUTOEXEC.BAT; do mattrib -r -h -s -i $I ::/$f 2>/dev/null || true; mcopy -o -i $I $f ::/$f; done
mcopy -s -o -i $I $W/un/MCADAM ::/
bash $T/mkd.sh
