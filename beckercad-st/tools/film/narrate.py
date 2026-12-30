import subprocess, sys, os, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from script import LINES
W = os.environ['FILM_WORK']; tot = 0
only = sys.argv[1:]
for i, text in LINES:
    p = f'{W}/voice/{i}.wav'
    if not only or i in only:
        subprocess.run(['timeout', '300', os.environ['OLDCAD_DATA']+'/shared/voice/speak', p, text], check=True, stdout=subprocess.DEVNULL)
    if os.path.exists(p):
        w = wave.open(p); d = w.getnframes()/w.getframerate(); tot += d; print(i, round(d, 2), end='; ')
print('total', round(tot, 1))
