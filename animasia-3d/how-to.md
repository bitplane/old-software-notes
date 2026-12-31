# Running Animasia 3-D (Apple IIGS) in MAME, in tools/box

Needs: MAME 0.285 `apple2gs` ROMs, the four program disks (`original/`), and **GS/OS 6** (not on the disks). Used:
`System.Disk.po` of System 6.0.4, 819200 bytes, sha256 496f8d80d524ded42398e7b24f62694a1562d4bbe5d933eacbf391f3a26b599a, from
https://mirrors.apple2.org.za/ftp.apple.asimov.net/images/gs/os/gsos/Apple_IIGS_System_6.0.4/PO%20Disk%20Images/
Kit and work folder: `~/work/animasia-3d/` (roms/, roms2/, run/, scripts/, shots/). Scripts: `tools/` here
(copy them to `$W/scripts`, set `SANDBOX=.../tools/sandbox` for start.sh). Display :280. 4M RAM.

## Steps (every one with `tools/box timeout 115 bash -c '...'`)
1. Fresh copies: run/sys.po, run/d1.2mg (program disk 1). `blankpro.py run/data8.po 1600 DATA` makes the data disk.
2. `BOOT=25 bash scripts/boot.sh run/sys.po run/d1.2mg`; then `step.sh "k Return" fast "w 30" slow` (MAME's ROM warning).
3. `step.sh "dc 601 192" "w 8"` (Animasia.3D disk), `step.sh "dc 215 165" fast "w 95" slow` (program). Splash, then a
   grey desk with the menu bar after about 2-3 emulated minutes. Nothing asks for a serial or key.
4. ⌘N = `"k Alt_L+n"` (new world, about 1 min). ⌘O open, ⌘S save.
5. **Disks.** The program disk has 10K free. After the program is up, swap the system disk for the data disk:
   `"cmd unload :fdc:2:35dd" "cmd load :fdc:2:35dd <data8.po>"`. In the file dialog press Disks (screenshot 444,176 in
   Save; 478,199 in Open) and double-click :DATA. When the program says "Please insert the disk: SYSTEM.DISK" (it did on
   Open after a restart), load sys.po, press Return; then "Please insert the disk: DATA", load data8.po, Return.
   A blank 5.25in ProDOS disk inserted after boot was not listed.
6. MAME writes a disk back only when it is unloaded or MAME exits: unload, then `stop.sh`.

## Driving
- Screenshot pixels (704x528). `step.sh` resumes MAME, runs drive.py steps and stops it again (kill -STOP on the whole tree).
- Menus: press on the title, wait, move to the item, wait, release: `"p 90 52" "w 4" "m 130 189" "w 3" "r 130 189" "w 15"`
  (Save As). Without the waits the choice is lost.
- Typing: `t BOX` arrived as only `O`. Use one `k` per lower-case letter (`saveas.sh name`).
- Never send BackSpace outside a text field: it deletes the selected object, or opens "Delete which objects...".
- A save takes about half a minute of emulated time; a script of saveas plus another menu overruns a 115 s timeout.
- ⌘ = Alt_L. Option (to pick points) is NOT found yet: Alt_R+click and Super_L+click did not select points.

## Added 30 Dec 2026 (use this instead of the disk swapping above)
- Data disk on 5.25in, no swaps: `blankpro.py run/data5.po 280 DATA`, then write bytes 01 AD E8 C0 4C 00 C5 at offset 0 (a boot block that passes on to slot 5, or the IIGS tries to boot the blank disk). `MOPTX="-flop1 $W/run/data5.po" bash scripts/boot.sh run/sys.po run/d1.2mg`. In file dialogs press Disks and open `.APPLEDISK5.25A` (row y 221); it then shows "DATA (ProDOS)".
- Option = `"kd 108"` ... `"ku 108"` (keycode). Not `Alt_R`, which also sends Command.
- tools/drive.py now waits until the pointer is steady (clicks landed wrong without it); tools/boot.sh takes MOPTX.
- Longer scripts than 3 minutes: run them in the background.
