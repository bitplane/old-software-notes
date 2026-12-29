import sys,re,glob,os
# first draft only: guide.md has since been rewritten by hand, so this writes guide.generated.md in $J
PROGS=os.environ['PROGRAMS']   # the workshop's programs folder
S=PROGS+'/varicad-1999-demo/new/'
v=sys.argv[1]; J=os.environ['J']+'/'
C=J+'p%s/drive_c/'%v; P=C+'Program Files (x86)/VariCAD'; U=C+'VariCAD/cfg'
K='ČüéďäĎŤčěĚĹÍľĺÄÁÉžŽôöÓůÚýÖÜŠĽÝŘťáíóúňŇŮÔšřŕŔ¼§'
def kam(b): return ''.join(chr(c) if c<128 else (K[c-128] if c-128<len(K) else '?') for c in b)
def norm(s): return re.sub(r'[ \t\r\n\0]+',' ',s).lower()
blob=[]; man=''
for root in (P,U):
    for f in glob.glob(glob.escape(root)+'/**/*',recursive=True):
        if os.path.isfile(f):
            b=open(f,'rb').read(); blob+=[b.decode('cp1250','replace'),kam(b),b.decode('cp852','replace'),b.decode('iso-8859-2','replace')]
            if os.path.basename(f).lower().startswith('man'): man+=b.decode('latin-1')
big=norm('\x01'.join(blob))
def found(s): return all(len(p)<3 or norm(p) in big for p in [x.strip(' :.…?!,[]') for x in re.split(r'[…]|\[|\(F\d[^)]*\)|/|\]',s)])
def cmdset(p): return {l.split(';')[0].strip() for l in open(p,encoding='cp1250',errors='replace') if ';' in l and not l.startswith('#')}
W99=J+'../oc-learn-varicad-1999-demo/wineprefix/drive_c/Program Files (x86)/VariCAD/lib/commands.cz'
c99=cmdset(W99); cv=cmdset(P+'/lib/commands.cz'); gone=c99-cv
old=open(S+'guide.md',encoding='utf-8').read()
body,app=old.split('## All commands by menu',1)
sec={}; order=[]
for part in re.split(r'(?m)^(?=## )',body)[1:]:
    h=part.split('\n',1)[0][3:]; sec[h]=part; order.append(h)
ver={'98':'6.0-1.0','97':'5.1'}[v]
if v=='97':
    m=re.search(r'varicad demo (5\.1-[0-9.]+)',big); ver=m.group(1) if m else '5.1'
year={'98':'1998','97':'1997'}[v]; cd={'98':'January 1998','97':'July 1997'}[v]
ddir={'98':'draw','97':'vykresy'}[v]
# ---- menus from this version's own files
eng={}
for m in re.finditer(r'(?m)^\| `([^`]+)` \| ([^|]+) \| ([^|]+) \|$',app): eng[m.group(1)]=(m.group(2).strip(),m.group(3).strip())
heads={a.strip():b.strip() for a,b in re.findall(r'(?m)^(?:\*\*|### )([^*\n]+?) — ([^*\n]+?)(?:\*\*)?$',app)}
new={'tpa':'create parametric associations','kpa':'draw parametric associations','epa':'edit a parametric association','rkk':'development of a cone','rkr':'development: cone meeting pipe','rrh':'development of a prism','rro':'development of a pipe','rrr':'development: pipe meeting pipe','e32n':'3D to 2D without hidden-line removal','edi':'edit icons','ptv2':'parametric shapes (new form)'}
def menus(fn):
    path=U+'/'+fn
    if not os.path.exists(path): path=P+'/lib/cfg/'+fn
    L=[l.rstrip('\r\n') for l in open(path,encoding='cp1250',errors='replace') if l.strip() and not l.startswith('#')]
    M={}; cur=None
    for l in L:
        f=l.split(';')
        if len(f)==2 and f[1].strip().isdigit(): cur=f[0].strip(); M[cur]=[]
        elif cur: M[cur].append([x.strip() for x in f])
    return M
def walk(fn,title):
    M=menus(fn); out=['## '+title,'']; seen=set()
    def rec(name,trail):
        if name in seen or name not in M: return
        seen.add(name); rows=[]; subs=[]
        for f in M[name]:
            if len(f)<4 or not f[0]: continue
            lab,typ,tg=f[0],f[2],f[3]
            if typ=='1': subs.append((lab,tg.lstrip('_')))
            elif typ=='2':
                c=tg.lstrip('_'); e=eng.get(c,(None,None))[1] or new.get(c,'')
                rows.append('| `%s` | %s | %s |'%(c,lab,e))
        if rows: out.extend(['**'+(' > '.join(trail) or 'top level')+'**','','| command | Czech | English |','|---|---|---|']+rows+[''])
        for lab,tg in subs: rec(tg,trail+[lab+(' — '+heads[lab] if lab in heads else '')])
    rec('M0',[]); return '\n'.join(out)
appx='## All commands by menu\n\nTaken from this version\'s own menu files (`cfg\\menu.cz`, `menu3.cz`). The Czech is the program\'s; the English is mine. '
appx+='`lib\\commands.cz` lists %d command names; some are typed only. A blank English cell means the entry is self-explanatory from the Czech or was not worked out. Commands are typed without the leading underscore.\n\n'%len(cv)
appx+=walk('menu.cz','2D menus')+'\n'+walk('menu3.cz','3D menus')
menutext=appx
extra=sorted(c for c in cv if not re.search(r'\| `%s` \|'%re.escape(c),menutext))
appx+='\n## Command names in no menu\n\nListed in `lib\\commands.cz`, not reached from a menu (not all tried): '+', '.join('`%s`'%c for c in extra)+'.\n'
# ---- keys from this version's files
def keys(fn):
    path=U+'/'+fn
    if not os.path.exists(path): path=P+'/lib/cfg/'+fn
    return [l.strip().split(';')[:2] for l in open(path,encoding='cp1250',errors='replace') if ';' in l and not l.startswith('#')]
def kn(c): return '`%s` %s'%(c,eng.get(c,('',''))[1]) if c else ''
fk=', '.join('%s %s'%(k.replace('S','Shift+') if k.startswith('S') else k,kn(c)) for k,c in keys('fkeys.cz') if c)
ck=', '.join('%s %s'%(k,kn(c)) for k,c in keys('ctrlk.cz') if c)
keysec="### Keys\n\nFrom this version's key files (`cfg\\fkeys.cz`, `cfg\\ctrlk.cz`); only F2 = save has a confirmed effect through its command `ulo`.\n\n- Function keys: %s.\n- Ctrl keys: %s.\n"%(fk,ck)
if v=='98': keysec+="- Ctrl+A is `osb` here, not the union of solids.\n"
# ---- rewritten sections
own={}
intro=f"""# Using VariCAD Demo {ver} (Windows, Czech, {year})

VariCAD is a mechanical engineering CAD program by **VariCAD s.r.o. of Liberec, Czech Republic**. This demo, from the
{cd} cover CD of the Czech magazine Chip, has a Czech interface: 2D drafting, dimensioning, libraries of machine
parts, calculations and 3D solid modelling. It will not save drawings.

How to read this guide. Where it says **seen**, it was done in this version (running under Wine 11). **[manual]** means
the program's own Czech manual. The rest of the reference chapters was carried over from the guide to the later demo
7.0 (1999) after checking that the command names exist in this version's `lib\\commands.cz` and that quoted prompts
occur in its program files; the order of steps there was **not tried** here. Coordinates are in millimetres.
"""
w=f"""## What the demo will and will not write

| what | seen here |
|---|---|
| Save `ulo` (F2) | refused: **"demo nepíše soubory na disk"** |
"""
if v=='98':
    w+="""| Quit `kon` with a drawing changed | asks **"uložit změny draw\\priruba.dwb ?"** (save changes?). Answer **Ne** to leave. Pressing Ano (tried when the question came from closing the window) wrote no file and showed no message |
| Title-block data, `zin` | **written**: `draw\\priruba.inf` appeared (101 bytes: the mask name and the texts typed). The drawing itself was not saved |
| Batch converter `hks`, "z dxf" | **written**: a `.dwb` for every `.dxf` in the folder |

The converter window offers "z dxf", "do dxf" and "z igs" only; there is no IGES output. "do dxf" was not tried.
"""
else:
    w+="""| Quit `kon` with a drawing changed | asks **"uložit změny vykresy\\priruba.dwb ?"**; **Ano** answers **"demo nepíše soubory na disk"**, **Ne** leaves |
| Batch converter `hks`, "z dxf" | **no file appeared** in two tries (19 DXF files): a black console window flashed and closed. Under real Windows it may work |

The converter window offers "z dxf", "do dxf" and "z igs"; "do dxf" and "z igs" were not tried. So under Wine no way
to get a drawing out of this version was found.
"""
w+="\nNo demo notice appeared at start-up. Treat every session as temporary.\n"
own['What the demo will and will not write']=w
if v=='98':
    run="""- `VARICAD.EXE` is a self-extracting archive of an InstallShield 3 installer (`setup.exe`, `data.1`…). Unpack it
  with an unzip tool into an empty folder and run `setup.exe`: **Další** (Next) through the pages, **No** to
  "Chcete číst soubor README.TXT ?", OK. The last two boxes can hide behind the blue installer background; if the
  installer seems stuck there, bring them to the front.
- Program: `C:\\Program Files (x86)\\VariCAD`; working folder `C:\\VariCAD` (`cfg\\`, `draw\\`). Start with that as
  the working folder.
- First start: "neexistující nebo nepřístupné konfigurované adresáře požadované pro zápis" (missing folders `draw`,
  `backup`): press **"vytvořit chybějící adresáře"** (create them). Then upgrade notes (OK, Ven), then
  "upgrade privátních menu novými systémovými" (OK), then "změny se provedou až při novém spuštění VariCADu".
  Quit with `kon` and start again; if the program is killed instead, the notes come back."""
else:
    run="""- `varicad.exe` is a self-extracting archive of an InstallShield 3 installer (`setup.exe`, `data.1`…). Unpack it
  with an unzip tool into an empty folder and run `setup.exe`: Next through the pages, No to reading the README,
  OK. A box "Instalujete verzi pro Win95 do WinNT" (you are installing the Win95 version on WinNT) appeared: OK.
  Boxes can hide behind the blue installer background.
- Program: `C:\\Program Files (x86)\\VariCAD`; working folder `C:\\VariCAD`.
- First start: "neexistující nebo nepřístupné konfigurované adresáře požadované pro zápis" (missing folders
  `vykresy` drawings, `bloky` blocks, `symboly` symbols, `makra` macros, `backup`): press **"vytvořit chybějící
  adresáře"** (create them)."""
own['Running it today']="## Running it today\n\nSeen under Wine 11.\n\n"+run+"""
- The window is sized from the screen when the program starts and may hang off it: move it to the top left corner.
  Resizing it afterwards did not move the contents.
- Send function keys carefully when scripting: an F4 that arrives as Alt+F4 closes the program.
"""
bar={'98':"Soubor (File), Menu (drawing and editing), Pohled (View), Snap, Výběr (Selection), **F3**, **F4** (the two options of the current prompt), Knihovny (Libraries), Nastavení (Settings), Undo, Redo, Help, **3D** (reads 2D in 3D). In 3D F3 and F4 are not on the bar",
     '97':"Soubor (File), Menu (drawing and editing), Pohled (View), Snap, Výběr (Selection), Knihovny (Libraries), **Změna** (change: settings), Undo, Redo, Help, **3D** (reads 2D in 3D). The 3D bar is Soubor, Menu, Pohled, Snap, Výběr, Změna, Help, 2D"}[v]
own['The screen']=f"""## The screen

Seen.

- **Menu bar:** {bar}.
- **Drawing area:** black with a dot grid.
- **Top right box:** current layer, colour and line style, cursor position.
- **Icon panel** down the right side, four buttons wide.
- **Prompt area** at the bottom; idle it says **"vyber položku z menu nebo zadej příkaz :"** (pick a menu item or
  type a command){' with the last command as `[name]` under it' if v=='97' else ''}.
"""
dlg='with units absent: sheet A0, A1, A2, A3, A4 or "jiný" (other; A3 reads 430 x 307), scale 1:1, 1:2, 1:5, 1:10, 2:1, 5:1 or "jiné", "síť zapnuta" (grid on), "Nastav síť" (set grid), OK'
own['Drawings and files']=f"""## Drawings and files

Drawings are `.dwb` files. The open dialog "vyber výkres k editaci" offers {'`*.dwb`, `*.dxf`, `*.igs`' if v=='98' else '`*.dwb`, `*.dwa`, `*.dxf`, `*.igs`'} (seen).
Its folder buttons are `{ddir}\\` and `…\\lib\\demo`.

- **New drawing:** `vyv`, click the name field "Soubor", type a new name, Enter. The dialog "Definice výkresu" says
  "… nebyl nalezen" (not found) and asks for the format ({dlg}). Seen.
- **Open / switch / close:** `vyv`, `dvy` (open another), `zvy`, `kvy`.
- **Attach** another drawing: `vca` [manual]. **Browse:** `vkr`, `vtx`.
- **View the whole sheet:** `zfo` (seen). **Zoom to everything:** `zau`.
- **Quit:** `kon`. It asks about a changed drawing (seen).

### DXF

`hks` opens "Hromadná konverze souborů" (batch conversion): "z dxf" (from DXF), "do dxf", "z igs"; folder buttons; the
list "Soubory ke konverzi"; "Konvertuj". It takes every file listed.
"""
if v=='98':
    own['Drawings and files']+="""
Seen: choose "z dxf", right-click a file in the list; every `.dxf` in the folder became a `.dwb`. Nineteen small DXF
files (lines, circles, arc, polyline, point, solid, text, dimension, block, layers, colours, dashed line) gave files
**byte for byte the same** as the 1999 demo gives, so the `.dwb` format the converter writes did not change between
6.0 and 7.0. DXF text is read as code page 852 (Windows-1250 accents are lost).
"""
own['Drawings and files']+="\n`vbl` (insert block) also takes a DXF into the open drawing (not tried here).\n"
if v=='98':
    fl="""## First drawing: a flange, step by step

Seen in this version. Diameter 100, bore 30, four 10 mm holes on a 70 pitch circle.

1. `vyv`, type a new name `priruba`, Enter, OK.
2. `ram` (frame), `zfo`.
3. `ksr`; press `k`, type `150,150`, Enter; radius `50`, Enter; Esc.
4. The same with radius `15` (bore), and at `185,150` radius `5` (one hole).
5. `rot`; `k`, `150,150`, Enter; angle `90`, Enter; copies `3`, Enter. Click the small circle **where no other line
   passes** (at 45 degrees, not on its top or right: there the click takes the pitch circle or a centre line), then
   right click. Esc.
6. `ksr` at `150,150` radius `35` (pitch circle). `mst`, button **3**, click the pitch circle, right click, Esc.
7. `osy`, "Kružnic", click the outer circle, right click, Esc.
8. `kdi`, click the outer circle, click a place, Enter: ⌀100. Likewise the bore: ⌀30. Esc.
9. Hole spacing with `kho` and the `@` (arc centre) snap: **did not give 70** in two tries here (75 and 65,8: one end
   did not snap). Check the number before you confirm, and `und` if it is wrong.
10. `tex`, click, type `4 OTVORY 10`, Enter, Enter, Esc.
11. Knihovny > Razítka, click the first form; press `L`, click the lower right corner of the inner frame, Enter, Esc.
12. `zin`; click the folder button `…\\lib\\cfg\\`, then `stand.ims`; answer **Ano** to "vykreslit informace do razítka
    - tabulky ?"; click NÁZEV, type `PRIRUBA`, Enter, OK; click the same corner of the frame, Enter.
13. `ulo` answers "demo nepíše soubory na disk". The title-block texts are in `draw\\priruba.inf`.
"""
    pl="""## First model: a drilled plate in 3D

Seen in this version up to step 6.

1. `3d` (or the **3D** word on the menu bar).
2. `3hr` (box): fields **c, a, b**; type `60`, Tab, `20`, Tab, `80`, Enter, Enter. Press `k`, type `0,0,0`, Enter,
   right click. `piz`, `zau`.
3. `3di` (hole): at "vyber těleso, do kterého se vrtá díra" click an edge of the plate. Dialog: d `30`, l `20`,
   l1 `5`, Enter, Enter (further fields a, l2, d2; ticks "sražení hrany", "zahloubení", "kuželové dno"). Press `k`,
   type `-10,0,30`, Enter, right click, Esc.
4. `obj`, click an edge, right click: a window gives volume and centre of gravity. At the default precision it read
   **83968.5 mm³** (z 29.9961); the exact figure for this plate is about 81900, so choose a finer precision (F4 at
   the prompt, not tried) if the number matters.
5. `plb`, `zau`: the drilled face.
6. `e32`: no options dialog; "vyber položky k exportu do 2D": press `a`, right click; "ukaž referenční bod
   vkládání": click; "připojený export ze 3D": **Zachovat** (keep; or Posunout move, Zrušit cancel); then a menu
   "Pokračovat / Konec, 3D / Konec, 2D" (not chosen in a way that showed the result here).
"""
else:
    fl="""## First drawing: a flange, step by step

Diameter 100, bore 30, four 10 mm holes on a 70 pitch circle. Steps 1-6 seen in this version.

1. `vyv`, type `priruba`, Enter, OK.
2. `ram` (frame), `zfo`.
3. `ksr`; press `k`, type `150,150`, Enter; radius `50`, Enter; Esc.
4. The same with radius `15`, and at `185,150` radius `5`.
5. `rot`; `k`, `150,150`, Enter; angle `90`, Enter; copies `3`, Enter; click the small circle where no other line
   passes, right click, Esc.
6. `kdi`, click the outer circle, click a place, Enter: ⌀100. Esc.
7. Not tried here: pitch circle with `ksr` and `mst`, centre lines `osy`, `kho`, `tex`, a title block from Knihovny >
   Razítka, `zin` (its mask list in `…\\lib\\cfg\\` is `razitko.ims`, `stand.ims`, `tab.ims`: seen).
8. `ulo` answers "demo nepíše soubory na disk".
"""
    pl="""## First model: a drilled plate in 3D

1. `3d` (seen).
2. `3hr` (box): fields **c, a, b**; type `60`, Tab, `20`, Tab, `80`, Enter, Enter; `k`, `0,0,0`, Enter, right click;
   `piz`, `zau` (seen).
3. `3di` (hole): click an edge of the plate at "vyber těleso, do kterého se vrtá díra"; a click that misses says
   "položka nenalezena". **Look at the dialog before typing**: typing 30, 20, 5 with Tabs, as the later versions take
   d, l, l1, drilled a hole of only about 5 mm here, so fill each field by clicking it.
4. `obj`, click an edge, right click: volume and centre of gravity (seen; the default precision is rough).
5. `plb`, `zau`: the drilled face. `e32` asks "vyber položky k exportu do 2D" at once (seen; not completed).
"""
own['First drawing: a flange, step by step']=fl
own['First model: a drilled plate in 3D, and its drawing']=pl
M=menus('menu.cz')
lib=[f[0] for f in M.get('MenuKnihovny',[]) if len(f)>3]
own['Standard parts']="## Standard parts\n\nThe 2D menu **Knihovny** holds (from this version's menu file): "+', '.join(lib)+""".
Pick a standard from the picture window "vyber prvek", choose size and length, OK, click the reference point, Enter.
Only Razítka (title blocks) was opened here%s. The set of standards inside each library is not listed: it was not
compared with other versions.
"""%('' if v=='98' else ' in neither form')
if v=='97': own['Standard parts']=own['Standard parts'].replace('Only Razítka (title blocks) was opened here in neither form.','No library was opened here.')
own['Help']="""## Help

F1 is help on the current step, `man` the Czech manual (from the program's key and command files). The manual is in
`lib\\` (`man.cz`, Kamenický code"""+(", and `man.1250`, Windows-1250" if os.path.exists(P+'/lib/man.1250') else "")+""").
"""
own['Traps']="""## Traps

1. **Drawings cannot be saved.** Answer Ne when quitting.
2. A click where lines cross may pick the wrong one: in `rot` it took the pitch circle and then a centre line (seen).
3. A dialog that does not appear may be behind the window (installer).
4. Views do not zoom to fit after changing: `zau`.
5. The volume from `obj` at default precision is noticeably off (seen).
"""
own['Printing [manual]']="## Printing [manual]\n\n`wps` prints on the default Windows printer, `wpr` lets you choose one, `ntw` sets line widths per colour. Not tried.\n"
own['Settings (menu Nastavení)']=None
sm='MenuNastaveni' if v=='98' else None
rows=[]
for name,items in M.items():
    if name.startswith('MenuNastaveni') or name.startswith('MenuZmen'):
        rows+=['- `%s` %s'%(f[3].lstrip('_'),f[0]) for f in items if len(f)>3 and f[2]=='2']
own['Settings (menu Nastavení)']="## Settings (menu %s)\n\nEntries in this version's menu file (none opened here):\n\n"%('Nastavení' if v=='98' else 'Změna')+'\n'.join(rows or ['- see "All commands by menu" below'])+"\n\nFiles in `C:\\VariCAD\\cfg`: menus `menu.cz`, `menu3.cz`, icons `imenu.cz`, keys `fkeys.cz`, `ctrlk.cz`, `system.con`.\n"
# ---- filter carried-over chapters
drop=['Under Wine','step mode','Under Wine the second','81965','32 sides','answered "makro','pre-filled','5.00 kN','neznámý příkaz"','M6 x 40','length 3.75','gap from the dimension line','To Czech standards','Internet','may say its data file','first call','second use of a dialog','Enter does not close','works much better']
def bad(s):
    if any(d in s for d in drop): return True
    for t in re.findall(r'`([^`]+)`',s):
        for w_ in t.split():
            if w_ in gone: return True
    if '[manual' in s:
        cs=[t for t in re.findall(r'`([^` ]+)`',s) if t in cv]
        if cs and not any(c in man for c in cs): return True
    return any(not found(q) for q in re.findall(r'"([^"]{3,90})"',s))
def cell(c):
    for q in re.findall(r'"([^"]{3,90})"',c):
        if not found(q): c=c.replace('"%s"'%q,'(prompt)')
    return c
def filt(t):
    t=t.replace('"Select-mody pro jednotlivé výběry : L P A S ^ C N D mez …"','"Select-mody pro jednotlivé výběry"')
    out=[]; blocks=re.split(r'\n(?=\n|\||- |\d+\. |#)',t)
    for b in blocks:
        lead='\n' if b.startswith('\n') else ''; b=b.strip('\n')
        if not b: out.append(''); continue
        if b.startswith('#'): out.append(lead+b); continue
        if b.startswith('|'):
            cells=b.split('|'); first=re.findall(r'`([^`]+)`',cells[1]) if len(cells)>2 else []
            if first:
                keep=[c for c in first if c not in gone]
                if not keep: continue
                for c in first:
                    if c in gone: cells[1]=cells[1].replace('`%s`'%c,'').replace('/  /','/')
            b='|'.join(cell(c) for c in cells)
            out.append(lead+b.replace('**[manual]**','[manual]')); continue
        one=re.sub(r'\n\s*',' ',b)
        ss=re.split(r'(?<=[.!?]) (?=[A-Z`*"(\d])',one)
        kept=[s for s in ss if not bad(s)]
        if kept: out.append(lead+' '.join(kept))
    txt='\n'.join(out)
    txt=re.sub(r'(?m)^(#{2,3} .*)\n\n(?=#{2,3} |\Z)','',txt)
    return txt.rstrip()+'\n'
out=[intro]
for h in order:
    s=own.get(h) or filt(sec[h])
    if h=='Giving commands':
        s=filt(sec[h].split('### Keys')[0])+'\n'+keysec
    if h=='3D solids':
        s=s.replace('There is **no sphere, no torus and no intersection** command.','')
        s=s.replace('**z, x, y** in that order','**c, a, b** (seen)').replace('a box of x 20, y 80, z 60 reaches from x -10 to 10, y -40 to 40, z 0 to 60','a box typed 60, 20, 80 is 20 x 80 x 60 along x, y, z')
    if h=='Calculations': s=s.split('**Bearing example**')[0].rstrip()+'\n'
    if h=='Entering points': s=s.replace('The prompt says **F3** ends number entry.','')
    out.append(s)
g='\n'.join(x.rstrip()+'\n' for x in out)+'\n'+appx
if v=='98': g=g.replace('## Measuring and information','## Parametric associations and developments\n\nNot in the later 7.0 demo (command lists compared): `tpa`, `kpa`, `epa` make, draw and edit parametric associations; `tpa` asks "vyber položky do asociace" (seen). `rkk`, `rkr`, `rrh`, `rro`, `rrr` are developments of cones, prisms and pipes; `rkk` opens a form for a truncated cone: angles ALFA, BETA, GAMA, TAU, heights V1, V2, divisions N1, N2, a file for the results, "pozicovat / nepozicovat" (seen, not run). `e32n` exports 3D to 2D without hidden-line removal.\n\n## Measuring and information')
else: g=g.replace('## Measuring and information','## Parametric associations and developments\n\nNot in the later 7.0 demo (command lists compared, none tried here): `tpa`, `kpa`, `epa` make, draw and edit parametric associations; `rkk`, `rkr`, `rrh`, `rro`, `rrr` are developments of cones, prisms and pipes; `e32n` exports 3D to 2D without hidden-line removal; `ptv2` parametric shapes; `edi` edits icons.\n\n## Measuring and information')
g=re.sub(r'\n{3,}','\n\n',g)
N=J+'generated-%s'%year
os.makedirs(N+'/notes',exist_ok=True)
open(N+'/guide.generated.md','w').write(g)
left=[q for q in re.findall(r'"([^"\n]{3,90})"',g.split('## All commands by menu')[0]) if not found(q)]
gonel=sorted({t for t in re.findall(r'`([^` ]+)`',g) if t in gone})
print(v,ver,'lines',g.count('\n'),'commands',len(cv),'gone-cmds left',gonel,'unfound quotes',left[:14])
