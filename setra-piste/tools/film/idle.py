#!/usr/bin/env python3
"""Wait until Piste.exe has nothing to do: idle.py [MIN_SECONDS] [LIMIT]"""
import glob, sys, time
def pids():
    out = []
    for p in glob.glob("/proc/[0-9]*/cmdline"):
        try:
            c = open(p, "rb").read()
        except OSError:
            continue
        if c.startswith(b"C:\\Piste\\Piste.exe") or c.startswith(b"Piste.exe") or c.startswith(b"C:\\windows\\system32\\explorer") :
            out.append(p.split("/")[2])
    return out
def state(ps):
    r = []
    for p in ps:
        try:
            s = open(f"/proc/{p}/stat").read().rsplit(")", 1)[1].split()
            r.append((s[0], s[11], s[12]))
        except OSError:
            pass
    return r
def idle(minwait=0.4, limit=90, need=6, step=0.12):
    time.sleep(minwait); ps = pids(); t = time.time(); last = None; n = 0
    while time.time() - t < limit:
        s = state(ps)
        n = n + 1 if s == last and all(x[0] == "S" for x in s) else 0
        last = s
        if n >= need: return True
        time.sleep(step)
    return False
if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]]
    if not idle(*(a or [0.4])): print("NOT IDLE")
