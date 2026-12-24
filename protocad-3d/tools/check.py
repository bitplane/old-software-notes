# check.py FILE.PCF - compares the drawing with the design: every ring's radius and height, and the blocks. Run with python3 -I
import sys,struct,re,subprocess,math,collections
out=subprocess.run(['python3','-I','pcf.py',sys.argv[1],'-f'],capture_output=True,text=True).stdout
L=[l for l in out.split('\n') if 'type 24' in l or 'type 14' in l or 'type 23' in l]
bb=collections.Counter()
for l in L:
    p=[tuple(map(float,m)) for m in re.findall(r'\((-?[\d.]+),(-?[\d.]+),(-?[\d.]+)\)',l)]
    if not p: print(l[:100]); continue
    lay=re.search(r'layer +(\d+)',l).group(1); lo=[min(q[i] for q in p) for i in range(3)]; hi=[max(q[i] for q in p) for i in range(3)]
    print(f"  L{lay} {len(p):3} pts x {lo[0]:g}..{hi[0]:g} y {lo[1]:g}..{hi[1]:g} z {lo[2]:g}..{hi[2]:g}")
