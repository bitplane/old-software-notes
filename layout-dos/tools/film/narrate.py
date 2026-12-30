#!/usr/bin/env python3
"""Voice every cue of take.py into OUTDIR and write script.tsv. narrate.py OUTDIR (inside tools/box)"""
import ast, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; os.makedirs(out, exist_ok=True)
SPEAK = os.environ['SHOP'] + '/shared/voice/speak'
INTRO = ('01-intro', "I had a letter from the insurance man. He wants to know what's in my shop, what it'd cost to replace, and where it all stands. So I'm going to draw him the place.")
cues = [INTRO]
for n in ast.parse(open(here + '/take.py').read()).body:
    if isinstance(n, ast.FunctionDef):
        for d in n.decorator_list:
            if isinstance(d, ast.Call) and d.func.id == 'cue': cues.append((d.args[0].value, d.args[1].value))
with open(out + '/../script.tsv', 'w') as f:
    for cid, text in cues: f.write(f'{cid}\t{text}\n')
for cid, text in cues:
    if os.path.exists(f'{out}/{cid}.wav') and os.path.getsize(f'{out}/{cid}.wav') > 1000: continue
    r = subprocess.run([SPEAK, f'{out}/{cid}.wav', text], capture_output=True, text=True, timeout=400, check=True)
    print(cid, r.stdout.strip().replace('\n', ' | ')[:300])
