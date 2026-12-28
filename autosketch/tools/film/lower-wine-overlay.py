"""Lower the invisible Wine window that can intercept clicks on the capture display."""

from ctypes import CDLL, c_char_p, c_ulong, c_void_p
import re
import subprocess
import sys

if len(sys.argv) != 2 or not re.fullmatch(r":[1-9][0-9]{2,}", sys.argv[1]):
    raise SystemExit("Usage: lower-wine-overlay.py :assigned-display")

display_name = sys.argv[1]
tree = subprocess.check_output(
    ["xwininfo", "-display", display_name, "-root", "-tree"], text=True
)
xlib = CDLL("libX11.so.6")
xlib.XOpenDisplay.argtypes = [c_char_p]
xlib.XOpenDisplay.restype = c_void_p
xlib.XLowerWindow.argtypes = [c_void_p, c_ulong]
xlib.XCloseDisplay.argtypes = [c_void_p]

# Match top-level, unnamed windows as large as the rehearsal Xvfb screen.
for window_id in re.findall(
    r"^     (0x[\da-f]+) \(has no name\): \(\)  1280x960\+0\+0", tree, re.M
):
    info = subprocess.check_output(
        ["xwininfo", "-display", display_name, "-id", window_id], text=True
    )
    if "Class: InputOnly" not in info or "Override Redirect State: yes" not in info:
        continue
    display = xlib.XOpenDisplay(display_name.encode())
    if not display:
        raise SystemExit(f"Could not open {display_name}")
    xlib.XLowerWindow(display, int(window_id, 16))
    xlib.XCloseDisplay(display)
