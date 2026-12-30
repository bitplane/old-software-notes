import sys, wave, subprocess
from st import *
rec = "--rec" in sys.argv
s = ST()
exec(open(W / "scripts/cues.py").read())
parts = [l.split(" | ")[0] for l in open(W / "script.txt") if " | " in l]
names = [n for n in parts if "c" + n in globals()]
def main():
    boot(); s.move(400, 300, 0.5)
    if rec:
        v0 = s.q(); s.ctl("hatari-shortcut recanim"); s.waitv(20); open(W / "rec.txt", "w").write(str(v0))
    with open(W / "cues.tsv", "w") as out:
        for n in names:
            sec = 0
            for q in parts:
                if q.rstrip("+") == n:
                    with wave.open(str(W / "voice" / f"{q}.wav")) as f: sec += f.getnframes() / f.getframerate() + .4
            v0 = s.q(); globals()["c" + n](); done = (s.q() - v0) / HZ
            if rec: s.until(v0 / HZ + .3 + sec + .6)
            v1 = s.q()
            print(n, f"voice {sec:.1f} actions {done:.1f}", flush=True)
            print(n, v0, v1, sep="\t", file=out, flush=True)
            subprocess.run(["import", "-window", "root", str(W / "shots" / f"p{n}.png")], env=s.env)
    if rec: s.wait(1); s.ctl("hatari-shortcut recanim"); s.waitv(20)
main()
