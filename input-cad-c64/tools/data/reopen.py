import sys,os,glob; sys.path.insert(0,os.path.expanduser('~/work/input-cad-c64/scripts'))
from lib import *
F=os.environ.get('WORKSHOP','.')+'/programs/input-cad-c64/new/testdata/fine'
def src(n,kd): return '%s.%s'%(n.replace('-',' ').ljust(14),kd)
files=sys.argv[1:] or sorted(x for x in os.listdir(F) if x[-2]=='.')
subprocess.run(['c1541','-format','read,01','d64','read.d64'],capture_output=True)
for f in files:
    n,kd=f.rsplit('.',1); subprocess.run(['c1541','read.d64','-write',F+'/'+f,src(n,kd)],capture_output=True)
mon('detach 8'); mon('attach "%s/read.d64" 8'%W); mon('warp on'); w(.5)
def cleared():
    k('l'); w(.4); k('g'); w(.4); k('j'); w(1.0); k('STOP'); waitfor('HAUPTMENUE')
cur=0
for f in files:
    n,kd=f.rsplit('.',1); d=open(F+'/'+f,'rb').read()
    try:
        cleared(); k('s'); waitfor('DATENART'); setname(n)
        i=KINDS.index(kd); k(*(['a']*((i-cur)%7))); cur=i; w(.2)
        k('l'); w(2.0); waitfor('DATENART',80); w(.8)
        s=scr()
        if 'FEHLER' in s or ('NAME: '+n.replace('-',' ').upper()) not in s: raise RuntimeError('load: '+s)
        # the loaded data must be in memory: search for the longest run of the file's body
        body=d[46:-17] if kd=='g' else d[2:-17] if kd=='l' else d[2:-9] if kd in 'ot' else b''
        found='-'
        if kd in 'glt' and len(body)>=8:
            mon('bank ram'); o=mon('hunt 0200 ffff '+' '.join('%02x'%x for x in body[:8])); mon('bank cpu')
            found='mem' if any(len(t)==4 and all(c in '0123456789abcdef' for c in t) for t in o.split()) else 'NOTMEM'
        k('STOP'); waitfor('HAUPTMENUE'); k('z'); waitfor('FREIER')
        out=f.replace('.g','') if kd=='g' else n+'-'+kd
        if kd=='k': k('l'); w(1.2); shot(out); k('STOP')
        elif kd=='i': k('o'); w(1.2); shot(out); k('STOP')
        else:
            if kd=='p' or n=='positions': w(1); shot(out if kd=='p' else out+'-menu')
            if kd!='p':
                k('RET'); w(2.0 if n.startswith('many') else 1.0); shot(out); k('STOP')
        waitfor('FREIER'); k('STOP'); waitfor('HAUPTMENUE')
        print(f,'ok',found,flush=True)
    except Exception as e:
        print(f,'FAILED',str(e)[:400].replace('\n','|'),flush=True)
        break
