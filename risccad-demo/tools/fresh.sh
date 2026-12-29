# fresh.sh - restart RISC OS, open a blank drawing and put the windows out of the way (Snap right, help bar bottom)
. "$(dirname "$0")/env.sh"; bash $W/tools/stop.sh; BOOT=36 bash $W/tools/run.sh
python3 $W/tools/a.py g:695,523,695,200 w:3
for i in 1 2 3; do
  python3 $W/tools/a.py c:897,757 w:6 s:fr
  python3 -I -c "import sys;from PIL import Image;sys.exit(0 if Image.open('$W/shots/fr.png').convert('RGB').getpixel((500,400))==(255,255,255) else 1)" && break
done
python3 $W/tools/a.py g:44,150,975,150 w:.5 c:700,400 w:.5 g:7,60,7,710 w:1 c:700,400 s:fresh
