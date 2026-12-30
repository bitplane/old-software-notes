# perform.py [--rec]: run the cues in the live Hatari, timed to the spoken lines; writes cues.tsv (frames) for the cut
import sys, wave, subprocess
from st import *
rec = "--rec" in sys.argv
s = ST(); fast = []; marks = []
exec(open(W / "scripts/cues.py").read())
parts = [l.split(" | ")[0] for l in open(W / "script.txt") if " | " in l]
names = [n for n in parts if "c" + n in globals()]
def main():
    s.move(330, 250, .5)
    if rec:
        v0 = s.q(); s.ctl("hatari-shortcut recanim"); s.waitv(20); open(W / "rec.txt", "w").write(str(v0))
    with open(W / "cues.tsv", "w") as out:
        for n in names:
            sec = 0
            f = W / "voice" / f"{n}.wav"
            if f.exists():
                with wave.open(str(f)) as w: sec = w.getnframes() / w.getframerate()
            del fast[:]; del marks[:]
            v0 = s.q(); globals()["c" + n](); done = (s.q() - v0) / HZ
            s.until(v0 / HZ + sec + .5 if not fast else s.v / HZ + .3)
            v1 = s.q()
            print(n, f"voice {sec:.1f} actions {done:.1f}", flush=True)
            print(n, v0, v1, ",".join(f"{a}:{b}" for a, b in fast) or "-", ";".join(",".join(map(str, m)) for m in marks) or "-", sep="\t", file=out, flush=True)
            subprocess.run(["import", "-window", "root", str(W / "shots" / f"p{n}.png")], env=s.env)
    if rec: s.wait(1); s.ctl("hatari-shortcut recanim"); s.waitv(20)
main()
