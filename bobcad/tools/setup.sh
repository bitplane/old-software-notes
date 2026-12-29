# First time only:  tools/box timeout 200 bash setup.sh
# Makes the Windows 3.1 disk folder and a floppy folder with the demo's files, and starts Windows.
# Then: File > Run (in Program Manager) > A:\SETUP.EXE
set -e
. "$(dirname "$0")/env.sh"; S=$(dirname "$0")
mkdir -p $W/c $W/a $W/shots
cp -r $HOME/work/quilt-pro/hd_fresh_C/WINDOWS $W/c/     # any installed Windows 3.1 folder with MouseSpeed=0 in WIN.INI
cp -r $shop/programs/bobcad/original/. $W/a/
chmod -R u+w $W/a
bash $S/start.sh
# The demo needs a 16-bit CTL3D.DLL (Microsoft's 3-D controls library) in WINDOWS\SYSTEM, which a plain
# Windows 3.1 lacks and the demo's setup does not install. Put one there: cp .../CTL3D.DLL $W/c/WINDOWS/SYSTEM/
