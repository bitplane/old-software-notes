"""Record AllyCAD picture by picture, in film time.

Every film picture is taken when the program has caught up, so a busy machine can't make the film stutter:
the pointer moves one film picture's worth, the program redraws, the screen is copied. The pointer isn't in
the copies. Its place, shape and button go into the log and render.py puts it back.
"""
import json, math, os, subprocess, time, wave
from xscreen import *

FPS = 30
X0, Y0, S = 620.4, 399.5, 8.69          # drawing (0,0) on the screen, and pixels to the metre


def px(x, y):
    return X0 + S * x, Y0 - S * y


class Film:
    def __init__(self, folder, voice, fast=False):
        os.makedirs(folder, exist_ok=True)
        self.folder, self.voice, self.fast = folder, voice, fast
        self.log, self.cams, self.says, self.shapes = [], [], [], {}
        self.last, self.n, self.down = None, -1, 0
        self.busy = 0                     # film picture at which the voice is free again
        self.ff = None if fast else subprocess.Popen(
            ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{WD}x{HT}",
             "-r", "30", "-i", "-", "-c:v", "libx264rgb", "-preset", "ultrafast", "-qp", "0", "-threads", "4", folder + "/screen.mkv"],
            stdin=subprocess.PIPE)

    # pictures
    def snap(self, n=1, g=None):
        if self.fast:
            self.log += [None] * n
            return
        g = grab() if g is None else g
        if self.last is None or not np.array_equal(g, self.last):
            self.ff.stdin.write(g.tobytes()); self.last = g; self.n += 1
        ser, hx, hy, a = cursor()
        if ser not in self.shapes:
            np.save(f"{self.folder}/cursor{ser}.npy", a); self.shapes[ser] = [hx, hy]
        self.log += [[self.n, round(pos[0], 1), round(pos[1], 1), ser, self.down]] * n

    def hold(self, sec):
        n = round(sec * FPS)
        if n > 0:
            self.snap(n, None if self.fast else settle(.12, 2))

    def now(self):
        return len(self.log)

    # voice
    def say(self, name, gap=.45):
        """start line NAME once the last one has finished"""
        self.until(self.busy + round(gap * FPS))
        with wave.open(f"{self.voice}/{name}.wav") as w:
            n = w.getnframes() / w.getframerate()
        self.says.append([self.now(), name]); self.t0 = self.now(); self.busy = self.now() + math.ceil(n * FPS)
        print(f"{self.now()/FPS:7.2f} {name} {n:.2f}", flush=True)

    def until(self, frame):
        if frame > self.now():
            self.hold((frame - self.now()) / FPS)

    def at(self, sec):
        """wait until SEC seconds into the present line"""
        late = self.now() - (self.t0 + sec * FPS)
        if late > 15: print(f"        late {late/FPS:.1f}s for {self.says[-1][1]} @{sec}", flush=True)
        self.until(self.t0 + round(sec * FPS))

    def done(self, extra=0):
        self.until(self.busy + round(extra * FPS))

    # camera: middle x, middle y, width in screen pixels; eased over SEC from now on
    def cam(self, x, y, w, sec=.9):
        h = w * 9 / 16
        x = min(max(x, w / 2), WD - w / 2); y = min(max(y, h / 2), HT - h / 2)
        self.cams.append([self.now(), round(sec * FPS), x, y, w])

    def full(self, sec=.9):
        self.cam(640, 360, 1280, sec)

    # hand
    def go(self, x, y, sec=None, live=False, slow=1):
        x0, y0 = pos; dist = math.hypot(x - x0, y - y0)
        if dist < .6: return
        sec = sec or min(1.25, .28 + dist / 850) * slow
        n = 5 if self.fast else max(4, round(sec * FPS))
        bend = min(18, dist * .06) * (1 if (x - x0) * (y - y0) >= 0 else -1)
        for i in range(1, n + 1):
            t = i / n; e = t * t * t * (t * (6 * t - 15) + 10); b = math.sin(math.pi * e) * bend
            move(x0 + (x - x0) * e - (y - y0) / dist * b, y0 + (y - y0) * e + (x - x0) / dist * b)
            time.sleep(.05 if live or self.fast else .02)
            if not self.fast: self.snap()
            else: self.log += [None] * max(1, round(sec * FPS / n))
        move(x, y); time.sleep(.12)

    def push(self, b=1, after=.2):
        """press and let go where the pointer is"""
        self.hold(.13); time.sleep(.2); g0 = settle(.2, 3)
        button(b, 1); self.down = b; time.sleep(.15); self.snap(4)
        button(b, 0); self.down = 0; time.sleep(.15)
        # the program reads the pointer's place when it gets round to the click: don't move before it has answered
        t = time.time()
        while time.time() - t < 2 and np.array_equal(grab(), g0): time.sleep(.05)
        time.sleep(.35); self.snap(1); settle(.25, 6); self.hold(after)

    def click(self, x, y, b=1, live=False, after=.2, sec=None):
        self.go(x, y, sec, live); self.push(b, after)

    def pt(self, x, y, after=.2, sec=None):
        """a point of the drawing, in metres"""
        self.click(*px(x, y), live=True, after=after, sec=sec)

    def drag(self, x0, y0, x1, y1, sec=1.2):
        self.go(x0, y0); self.hold(.12); button(1, 1); self.down = 1; time.sleep(.15); self.snap(3)
        self.go(x1, y1, sec, live=True); self.snap(3)
        button(1, 0); self.down = 0; time.sleep(.2); settle(.25, 4); self.hold(.2)

    def key(self, *names, after=.15):
        for k in names:
            press(k); time.sleep(.1); settle(.15, 4); self.hold(after)

    def type(self, text):
        for ch in text:
            press(ch); time.sleep(.07); self.snap(3)
        settle(.12, 2); self.hold(.15)

    def close(self):
        self.done(1.0)
        if self.ff: self.ff.stdin.close(); self.ff.wait()
        json.dump(dict(frames=self.log, cams=self.cams, says=self.says, shapes=self.shapes), open(self.folder + "/log.json", "w"))
        print(f"{self.now()/FPS:.1f} s, {self.n+1} pictures", flush=True)
