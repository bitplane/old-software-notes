"""grab.py - record the guest screen at 30 frames a second until cap/stop appears; writes cap/take.mkv and cap/t0."""
import os, subprocess, time
from PIL import ImageGrab
W = os.environ['FILM_WORK']
enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '800x600', '-r', '30', '-i', '-',
    '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv444p', '-threads', '2', W + '/cap/take.mkv'], stdin=subprocess.PIPE)
t0 = time.time(); open(W + '/cap/t0', 'w').write('%.3f' % t0); n = 0; late = 0
while not os.path.exists(W + '/cap/stop'):
    b = ImageGrab.grab(bbox=(320, 280, 1120, 880), xdisplay=':360').convert('RGB').tobytes()
    due = int((time.time() - t0) * 30) + 1
    if due - n > 2: late += due - n - 1
    while n < due: enc.stdin.write(b); n += 1
    d = t0 + n / 30 - time.time()
    if d > 0: time.sleep(d)
enc.stdin.close(); enc.wait(); print('frames', n, 'late', late)
