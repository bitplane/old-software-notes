#!/usr/bin/env python3
"""menu2md.py CAD.men - AllyCAD's menu file as a Markdown checklist (menus, then toolbars)."""
import re, sys
item = re.compile(r'(MENUITEM|BUTTON)\s+"([^"]*)"\s*(.*)$', re.I)
def braces(s): return re.findall(r'\{((?:[^{}"]|"[^"]*")*)\}', s)
menus, bars, path, mode = [], [], [], None
for line in open(sys.argv[1], encoding='cp1252', errors='replace'):
    s = line.strip()
    if s.startswith('//'): continue
    u = s.upper()
    if u.startswith('TOOLBAR'):
        mode = 'bar'; bars.append(('## Toolbar: ' + s.split('"')[1], [])); continue
    if u.startswith('MAINMENU'): mode = 'menu'; continue
    if u.startswith('POPUP') and mode == 'menu':
        name = s.split('"')[1].replace('&', '')
        if not path: menus.append(('## Menu: ' + name, []))
        else: menus[-1][1].append('  ' * (len(path) - 1) + f'- submenu **{name}**')
        path.append(name); continue
    if u == 'END' and mode == 'menu' and path: path.pop(); continue
    m = item.match(s)
    if not m: continue
    b = [x.strip().rstrip(';') for x in braces(m.group(3))]
    if m.group(1).upper() == 'MENUITEM':
        if not menus or not b: continue
        label = m.group(2).replace('&', '').replace('\\t', ' — key ')
        menus[-1][1].append('  ' * (len(path) - 1) + f'- [ ] {label} `{b[0]}` — {b[1] if len(b) > 1 else ""}')
    else:
        l, r, h = (b + ['', '', ''])[:3]
        bars[-1][1].append(f'- [ ] icon `{m.group(2)}`: left `{l}`, right `{r}` — {h}')
for title, rows in menus + bars:
    print(f'\n{title}\n'); print('\n'.join(rows))
