#!/usr/bin/env python3
# exp.py NAME... - in the box: open c:\work\fine\NAME.ocd again, picture, print to EPS, export DXF; log in s/exp.log
import sys,os,subprocess
exec(open(os.path.expanduser('~/work/ocad/s/mk.py')).read().split("if __name__=='__main__':")[0])
F='box/pfx/drive_c/work/fine/'
def pic(n): subprocess.run(['bash','-c',f'. s/lib.sh; shot re-{n} 884x676+10+94'])
def eps(n):
    m('k:ctrl+p','w:.8','win:Print','w:.4','299,301','299,463','d:470,531','k:Home','k:shift+End','t:10000','693,287','win:Print EPS','w:.5','k:Home','k:shift+End','t:c:\\work\\fine\\'+n+'.eps','k:Return','yes','w:1','settle')
    return os.path.exists(F+n+'.eps')
def dxf(n):
    m('k:alt+f','w:.4','k:e','w:.4','k:Return','win:Export DXF','w:.4','365,473','set:495,347:'+n+'-mm.dxf','w:.2','630,401','w:1.2','settle')
    return os.path.exists(F+n+'-mm.dxf')
subprocess.run(['bash','-c','. s/lib.sh; wake'])
for n in sys.argv[1:]:
    if not opn(n): print(n,'NOT OPEN',title(),flush=True); pic('fail-'+n); continue
    if n=='far-line': m(*ZM(8,0.78125,False),'m:700,600','w:1')
    pic(n)
    if n=='far-line': m(*ZM(4,12.5))
    r=['open']
    if '-e' in os.environ.get('WANT','-e-d'): r.append('eps' if eps(n) else 'NOEPS')
    if '-d' in os.environ.get('WANT','-e-d'): r.append('dxf' if dxf(n) else 'NODXF')
    print(n,*r,flush=True)
subprocess.run(['bash','-c','. s/lib.sh; nap'])
