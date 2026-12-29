#!/usr/bin/env python3
"""menutree.py UNCRUNCHED.TXT : one line per menu {n}: title: items[key]>target ; used-by
UNCRUNCHED.TXT is the output of VersaCAD's  crunch X.MNU /u /m"""
import re, sys
text = open(sys.argv[1], encoding='cp437').read().replace('\r', '')
menus, cur, item = {}, None, None
for line in text.split('\n'):
    m = re.match(r'^\{(\d+)\}\s*$', line)
    if m: cur = int(m.group(1)); menus[cur] = []; item = None; continue
    if line.startswith('{E}') or cur is None: continue
    m = re.match(r'^(.{1,4}?)\s+([yn])\s+(\d)\s+(\d+) (.{10}) (\S*)\s+(.*)$', line)
    if m:
        key, show, _, code, name, _, body = m.groups()
        item = dict(key=key.strip(), show=show, code=int(code), name=name.rstrip(), body=body)
        menus[cur].append(item)
    elif item is not None: item['body'] += '\n' + line
used = {}
for n, items in menus.items():
    for it in items:
        for t in re.findall(r'\b(?:p?menu)\((\d+)\)', it['body']):
            used.setdefault(int(t), set()).add(n)
def title(n): return menus[n][0]['name'] if menus.get(n) else ''
for n, items in menus.items():
    if not items: continue
    out, seen = [], set()
    for it in items[1:]:
        if it['name'] in ('[space]', '') or it['key'] in ('\\032', '/') or it['name'] in seen: continue
        seen.add(it['name'])
        tg = [int(t) for t in re.findall(r'\bmenu\((\d+)\)', it['body']) if int(t) != n]
        out.append(f"{it['name']}[{it['key']}]" + ('' if it['show'] == 'y' else '(hidden)') + (f">{tg[0]}" if tg else ''))
    by = ','.join(f'{u}' for u in sorted(used.get(n, ())) if u != n)
    print(f"{n} {title(n)}" + (f" <{by}" if by else '') + ': ' + ' '.join(out))
