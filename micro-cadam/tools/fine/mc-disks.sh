#!/bin/bash
# disks.sh: A: FreeDOS 1.4 start diskette with the program's drivers, C: a 32 MB FAT16 disk with the demo (run in tools/box, W = work folder)
set -e
export MTOOLS_SKIP_CHECK=1; cd $W/hd; A=a.img
cp ../fd/144m/x86BOOT.img $A
mcopy -n -i $A ::FREEDOS/BIN/COMMAND.COM command.com; mdeltree -i $A ::FREEDOS; mdel -i $A ::SETUP.BAT ::FDAUTO.BAT ::FDCONFIG.SYS
mcopy -o -i $A command.com ::/COMMAND.COM
D='C:\MCADAM\DRIVERS'
printf '%s\r\n' 'DEVICE=A:\HIMEMX.EXE' 'DOS=HIGH' 'LASTDRIVE=E' 'FILES=40' 'BUFFERS=20' "DEVICE=$D\\MSMOUSE.SYS /G:MOUSE" "DEVICE=$D\\IBMVGA12.SYS" "DEVICE=$D\\${PLOTDRV:-HPGL.SYS}" "DEVICE=$D\\GSSCGI.SYS" 'SHELL=A:\COMMAND.COM A:\ /E:1024 /P=A:\AUTOEXEC.BAT' > FDCONFIG.SYS
printf '%s\r\n' '@ECHO OFF' 'PROMPT $p$g' 'SET MCADAM= /dMOUSE /c03F8 /s050' 'SET JOURNAL=C:\MCADAM\' 'SET EPSON100=LPT1' 'SET PAPER_SIZE=11x8' 'SET PLOT_ID=7475' 'PATH=C:\MCADAM;A:\' 'C:\MCADAM\MSMOUSE.COM' 'C:' 'CD \MCADAM' > AUTOEXEC.BAT
unzip -o -q -j ../dl/himemx.zip BIN/HimemX.exe; mcopy -o -i $A HimemX.exe ::/HIMEMX.EXE; mcopy -i ../fd/144m/x86BOOT.img ::FREEDOS/BIN/MEM.EXE - > mem.exe; mcopy -o -i $A mem.exe ::/MEM.EXE
mcopy -o -i $A FDCONFIG.SYS AUTOEXEC.BAT ::/
python3 -I - <<P
import struct
n=64*16*63; f=open('c.img','wb'); f.truncate(n*512)
m=bytearray(512); m[446:462]=struct.pack('<B3sB3sII',0,b'\x01\x01\x00',6,b'\x0f\x3f\x3f',63,n-63); m[510:]=b'\x55\xaa'; f.write(m)
P
mformat -i c.img@@32256 -T $((64*16*63-63)) -h 16 -s 63 -H 63 ::
mcopy -s -o -i c.img@@32256 ../un/MCADAM ::/
qemu-img convert -O qcow2 c.img c.qcow2; qemu-img convert -O qcow2 a.img a.qcow2; ls -la
