"""mon.py SOCKET COMMAND...: drive the VM through the QEMU monitor. Commands (each one argument):
shot FILE.png | wait SECS | type TEXT | keys K1 K2 .. | move X Y | drag X1 Y1 X2 Y2 | click [X Y] | rclick [X Y] | dblclick [X Y] | quit | anything else is sent as is.
move/click use screen coordinates: the pointer is pushed into the top left corner, then moved out
(needs mouse acceleration off in the guest, MouseSpeed=0)."""
import socket, sys, time, os
from PIL import Image
s = socket.socket(socket.AF_UNIX); s.connect(sys.argv[1]); s.settimeout(10)
def read():
    data = b""
    while not data.endswith(b"(qemu) "): data += s.recv(65536)
    return data.decode("latin1")
read()
def send(t):
    s.sendall(t.encode() + b"\n"); return read()
names = {" ": "spc", ".": "dot", "\\": "backslash", "-": "minus", "/": "slash", ",": "comma", ";": "semicolon", "=": "equal", "'": "apostrophe", "[": "bracket_left", "]": "bracket_right"}
shifted = {":": "semicolon", "_": "minus", '"': "apostrophe", "*": "8", "?": "slash", "+": "equal", "%": "5", "(": "9", ")": "0", "&": "7", ">": "dot", "<": "comma", "!": "1", "#": "3", "{": "bracket_left", "}": "bracket_right", "|": "backslash", "~": "grave_accent"}
def move(x, y):
    for _ in range(8): send("mouse_move -200 -200"); time.sleep(.12)
    time.sleep(.05)
    while x or y:
        dx, dy = min(x, 60), min(y, 60); send(f"mouse_move {dx} {dy}"); x -= dx; y -= dy; time.sleep(.08)
    time.sleep(.15)
def press(b=1):
    send(f"mouse_button {b}"); time.sleep(.08); send("mouse_button 0"); time.sleep(.08)
for command in sys.argv[2:]:
    word, _, rest = command.partition(" ")
    if word == "wait": time.sleep(float(rest))
    elif word == "shot":
        out = os.path.abspath(rest); send(f"screendump {out}.ppm"); time.sleep(.3)
        Image.open(out + ".ppm").save(out); os.remove(out + ".ppm")
    elif word == "type":
        for c in rest:
            key = "shift-" + shifted[c] if c in shifted else names.get(c) or ("shift-" + c.lower() if c.isupper() else c)
            send("sendkey " + key); time.sleep(.06)
    elif word == "keys":
        for key in rest.split(): send("sendkey " + key); time.sleep(.2)
    elif word in ("move", "click", "rclick", "dblclick"):
        if rest: move(*map(int, rest.split()))
        if word == "click": press(1)
        elif word == "rclick": press(2)
        elif word == "dblclick": press(1); press(1)
    elif word == "drag":
        x1, y1, x2, y2 = map(int, rest.split()); move(x1, y1); send("mouse_button 1"); time.sleep(.2)
        dx, dy = x2 - x1, y2 - y1
        while dx or dy:
            sx, sy = max(-40, min(dx, 40)), max(-40, min(dy, 40)); send(f"mouse_move {sx} {sy}"); dx -= sx; dy -= sy; time.sleep(.1)
        time.sleep(.3); send("mouse_button 0")
    elif word == "quit": s.sendall(b"quit\n"); break
    else: print(send(command)[-600:])
