# reopen.py NAME...: opens each C:\D\NAME.BDF in a freshly started bCAD, without saving, and keeps a picture shots/re-NAME.png
import sys,os,hashlib,time
sys.path.insert(0,os.path.dirname(__file__)); import bc
def title(): return hashlib.md5(bc.grab().crop((30,4,610,26)).tobytes()).hexdigest()
seen=set()
bc.do('h','N'); seen.add(title())
for n in sys.argv[1:]:
    bc.do('O:c:\\d\\'+n,'w:1.2')
    t=title(); ok=t not in seen; seen.add(t)
    bc.shot('re-'+n)
    print(n,'opened' if ok else 'TITLE NOT NEW',flush=True)
