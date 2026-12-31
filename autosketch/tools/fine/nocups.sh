W=$(cd "$(dirname "$0")/.." && pwd)
cd "$W/pfx/drive_c/Program Files (x86)/Autodesk/AutoSketch" && wine SKETCH.EXE; wineserver -w
