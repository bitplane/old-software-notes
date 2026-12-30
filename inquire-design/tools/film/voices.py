#!/usr/bin/env python3
"""speak every say() line of take.py that has no wav yet (outside the box)"""
import ast, hashlib, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lines = [n.args[0].value for f in ("take.py", "coldopen.py") if os.path.exists(f"{H}/tools/{f}") for n in ast.walk(ast.parse(open(f"{H}/tools/{f}").read()))
         if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "say" and isinstance(n.args[0], ast.Constant)]
def go(t):
    f = f"{H}/voice/{hashlib.md5(t.encode()).hexdigest()[:10]}.wav"
    if not os.path.exists(f):
        r = subprocess.run([os.environ["OLDCAD"] + "/shared/voice/speak", f, t], capture_output=True, text=True); print(r.stdout.strip()[:300], r.stderr[-200:])
with ThreadPoolExecutor(3) as e: list(e.map(go, lines))
