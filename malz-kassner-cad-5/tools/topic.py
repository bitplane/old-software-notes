#!/usr/bin/env python3
# topic.py HELPTEXT NUMBER-OR-TITLE-REGEX ... : print topics from the text that winhlp.py made
import re, sys
parts = re.split(r'^=== (\d+)\. (.*?) ===$', open(sys.argv[1], encoding='utf-8', errors='replace').read(), flags=re.M)
for n, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
    for q in sys.argv[2:]:
        if q == n or (not q.isdigit() and re.fullmatch(q, title, re.I)):
            print(f'=== {n}. {title} ===\n{body.strip()}\n')
