#!/usr/bin/python3 -I
# draw.py PLANS [NAME...] - draw the named plans in the running program, save each as w/NAME.FCW, picture shots/p-NAME.png (runs on the emulator machine)
# In a plan: a plain line goes into a script file; "! a b c" is typed, a Return after each word (- is Return alone, "~" in a word is a space);
# "@ ..." goes to the mouse and key tool m; "NOSAVE" keeps it from saving; "ANY" accepts boxes; "FROM X" starts from w/X.FCW instead of the empty base
import sys, os, re, shlex, subprocess as S, time
D = os.path.expanduser('~/tmp/fastcad-32-learn'); os.chdir(D); os.environ['DISPLAY'] = ':501'; os.environ['PATH'] = D + '/tools:' + os.environ['PATH']
def sh(*a): return S.run(a, stdout=S.PIPE, stderr=S.STDOUT, text=True).stdout
def x(*a): sh('xdotool', *map(str, a))
def boxes():        # message boxes above the main window; closed ones can stay below it
    r = []
    for l in sh('xwininfo', '-root', '-tree').splitlines():
        if '("fcw32.exe"' not in l: continue
        if re.search(r'\.F(CW|CT|SC)"', l) and re.search(r' 1240x862\+', l): break
        if re.search(r'"(Warning|Error|FastCAD|Verifying[^"]*|Note)"', l) and 'IsViewable' in sh('xwininfo', '-id', l.split()[0]): r.append(l)
    return r
def g(l): m = re.search(r' (\d+)x(\d+)\+-?\d+\+-?\d+  \+(-?\d+)\+(-?\d+)$', l); return tuple(map(int, m.groups()))
def clear(n=''):
    for i in range(6):
        b = boxes()
        if not b: return
        if i == 0 and n: sh('import', '-window', 'root', '-crop', '1060x735+153+123', '+repage', f'PNG8:shots/p-{n}.png')
        w, h, X, Y = g(b[0]); x('mousemove', X + w//2, Y + h - 20, 'click', 1); time.sleep(.4); x('mousemove', 640, 940)
def prompt(): return S.run("import -window root -crop 64x14+30+886 +repage gray:- | md5sum | cut -c1-8", shell=True, stdout=S.PIPE, text=True).stdout.strip()
class Bad(Exception): pass
def alive():
    if not sh('mine').strip(): raise SystemExit('the program has ended')
def script(name, lines, wait=None):
    open(f'w/{name}.scr', 'w', newline='').write(''.join(l + '\r\n' for l in lines)); alive()
    if boxes(): raise Bad('box open before script')
    want = open('prompt.md5').read().strip()
    for t in range(4):
        x('mousemove', 640, 940, 'key', 'Escape', 'sleep', .15, 'key', 'Escape', 'sleep', .15, 'type', '--delay', 20, 'SCRIPTM'); x('key', 'Return'); time.sleep(.3)
        if prompt() == want: break
        clear(); x('mousemove', 400, 35, 'click', 1); time.sleep(.3)
    else: raise Bad('no script prompt')
    x('type', '--delay', 12, f'C:\\FCWORK\\{name}.scr'.upper()); x('key', 'Return'); quiet = 0; t0 = time.time()
    while time.time() - t0 < 25:
        time.sleep(.2); b = boxes()
        for l in b:
            if '"FastCAD"' in l and g(l)[1] == 82: x('key', 'n'); time.sleep(.3); b = boxes(); break   # save changes? no
        if b: raise Bad('box during script')
        if wait: 
            if os.path.exists(wait) and os.path.getsize(wait): time.sleep(.3); return
        elif time.time() - t0 > 1.2: return
        alive()
    raise Bad('nothing saved in 25 s')
def typed(words):
    for w in words:
        if w[0] == '*':     # *x,y clicks at a place in the drawing, in the view of the empty base (98.3 dots to a unit)
            a, b = map(float, w[1:].split(',')); X, Y = round(191.7 + 98.3*a), round(858.6 - 98.3*b); x('mousemove', X-6, Y-4); time.sleep(.1); x('mousemove', X, Y); time.sleep(.2); x('click', 1); time.sleep(.35)
            if boxes(): raise Bad('box after ' + w)
            continue
        if w != '-': x('type', '--delay', 15, '--', w.replace('~', ' ')); time.sleep(.05)
        x('key', 'Return'); time.sleep(.35)
        if boxes(): raise Bad('box after ' + w)
P = {}; n = None
for l in open(sys.argv[1]):
    l = l.rstrip('\n')
    if l.startswith('== '): n = l[3:].split()[0]; P[n] = []
    elif n and l and not l.startswith('//'): P[n].append(l)
if __name__ == '__main__':
    lab = []; bad = []
    for n in sys.argv[2:] or P:
        f = f'w/{n.upper()}.FCW'; seg = ['LOADM C:\\FCWORK\\BASE.FCW']; ok = True
        if os.path.exists(f): os.rename(f, f'old/{int(time.time()*10)}-{n}.FCW')
        try:
            clear(); k = 0; save = True; anyb = False
            for l in P[n]:
                if l == 'NOSAVE': save = False
                elif l == 'ANY': anyb = True
                elif l.startswith('FROM '): seg[0] = f'LOADM C:\\FCWORK\\{l[5:]}.FCW'
                elif l[0] in '!@':
                    if seg: script('step', seg); seg = []
                    if l[0] == '!':
                        try: typed(l[1:].split())
                        except Bad:
                            if not anyb: raise
                            clear()
                    else:
                        r = sh("m", *shlex.split(l[1:])); r and print(n, r)
                else: seg.append(l)
            if save: seg.append(f'SAVEASM C:\\FCWORK\\{n.upper()}.FCW')
            if seg: script('step', seg, f if save else None)
        except Bad as e:
            ok = False; bad.append(n); print('FAILED', n, e); sh('import', '-window', 'root', 'PNG8:shots/warn.png'); clear(n); x('key', 'Escape'); x('key', 'Escape')
        if ok: sh('import', '-window', 'root', '-crop', '1060x735+153+123', '+repage', '+dither', '-colors', '64', f'PNG8:shots/p-{n}.png')
        lab += ['-label', n + ('' if ok else '-FAIL'), f'shots/p-{n}.png']
    sh('montage', *lab, '-tile', '6x', '-geometry', '260x+3+3', 'PNG8:shots/s.png'); print('failed:', *bad)
