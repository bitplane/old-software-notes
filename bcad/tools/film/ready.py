"""Wait for the bCAD icon desktop and acquire the emulator mouse."""
import subprocess
import time
import bc

deadline = time.monotonic() + 16
while time.monotonic() < deadline:
    # Gray face of the bCAD menu and its blue desktop to the right.
    frame = bc.grab()
    if frame.getpixel((12, 12)) == (85, 85, 85) and frame.getpixel((19, 22)) == (170, 170, 170):
        subprocess.run(["xdotool", "mousemove", "630", "450", "click", "1"], check=True, timeout=3)
        break
    time.sleep(.2)
else:
    bc.shot("launch-failed")
    raise SystemExit("bCAD did not reach its icon desktop")
