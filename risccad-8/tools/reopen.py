#!/usr/bin/env python3
"""reopen.py NAME... - after a fresh start: open each $.D drawing by its path, read the window title by OCR,
picture it (shots/open-NAME.png) and close the window. Says BAD if the title isn't the drawing's name."""
import sys,subprocess,re,a
D='hostfs::hostfs.$.d'
def title():
    png=a.D+'/shots/title.png'
    subprocess.run(['import','-display',a.DISP,'-window','root','-crop','940x17+50+22','+repage','-resize','400%','-colorspace','Gray',png])
    return subprocess.run(['tesseract',png,'-','--psm','7'],capture_output=True,text=True).stdout.strip()
moved=False
for n in sys.argv[1:]:
    for c in ('k:F12','w:3','t:filer_run '+D+'.'+n,'w:1','k:Return','w:3','k:Return','w:4'): a.do(c)
    if not moved:
        for c in ('g:27,27,27,420','w:3'): a.do(c)
        moved=True
    t=title()
    ok=bool(re.match(re.escape(n)+r'\s+at\b',t))
    print(('ok ' if ok else 'BAD'),n,'title read:',repr(t),flush=True)
    a.do('s:open-'+n)
    for c in ('c:28,30','w:2'): a.do(c)
