#!/usr/bin/env python3
# Show each saved file again in the program: copy it over the program's own file, make it read-only,
# choose something else on the main screen and open the Print screen, which then cannot overwrite it.
import subprocess, time, os, glob, sys, shutil
W=os.environ.get('WORK') or os.path.expanduser('~/work/wild-things'); P=W+'/work/wp/drive_c/WGWildThings'
T=os.path.dirname(os.path.realpath(__file__))
TD=os.path.realpath(T+'/../../testdata')
def run(*a): subprocess.run([str(x) for x in a],check=True,stdout=subprocess.DEVNULL)
def click(x,y,w=1.0): run(T+'/ui.sh','click',x,y); time.sleep(w)
def shot(n): run(T+'/ui.sh','shot',n); return W+'/shots/%s.png'%n
def unlock():
    for f in ('Patterns.las','StyleSheet.dxf','pocket.las'):
        if os.path.exists(P+'/'+f): os.chmod(P+'/'+f,0o644)
def put(src,dst):
    shutil.copyfile(src,P+'/'+dst); os.chmod(P+'/'+dst,0o444)
def crop(f): return ['(',f,'-crop','1014x639+6+93','+repage',')']
chosen=None
def choose(x,y):
    global chosen
    if chosen!=(x,y): click(x,y,1.5); chosen=(x,y)
for sub in ('styles','pairs','pockets'):
    names=sorted({os.path.basename(f)[:-4] for f in glob.glob(TD+'/'+sub+'/*.LAS')})
    for n in names:
        if len(sys.argv)>1 and n not in sys.argv[1:]: continue
        las=TD+'/%s/%s.LAS'%(sub,n)
        base=n[:-5] if n.endswith('-FLAP') else n
        dxf=TD+'/%s/%s-STYLE.DXF'%(sub,base)
        if n.endswith('-FLAP') or n=='FLAP-ONLY' or not os.path.exists(dxf): dxf=None
        pocket=n.startswith('POCKET') or n=='FLAP-ONLY'
        unlock()
        if pocket:
            choose(245,93)                                  # Sun Hat
            want=(473,375) if 'PATCH' in n else (473,285)   # Round, or Patch for the Patch files
            choose(*want); chosen=None
            put(las,'pocket.las')
        else:
            choose(473,270)                                 # No Pocket
            choose(245,93) if n=='RAINHAT' else choose(245,198)
            put(las,'Patterns.las')
        if dxf: put(dxf,'StyleSheet.dxf')
        click(170,103,2.0)
        if dxf: click(513,417,1.0)
        click(596,518,4.0)
        parts=[]
        if pocket: click(150,78,1.5)
        parts+=crop(shot('ro-'+n))
        if dxf:
            click(248 if pocket else 150,78,1.5); parts+=crop(shot('ro-'+n+'-sheet'))
        out=TD+'/%s/screen/%s.png'%(sub,n)
        if dxf: run('convert',*parts,'+append','-resize','60%',out)
        else: run('convert',*parts,out)
        click(567,45,1.0)
        same=''
        orig=W+'/shots/pr-%s.png'%n
        if sub=='styles' and os.path.exists(orig):
            r=subprocess.run(['compare','-metric','AE','(',orig,'-crop','1014x639+6+93','+repage',')','(',W+'/shots/ro-%s.png'%n,'-crop','1014x639+6+93','+repage',')','null:'],capture_output=True,text=True)
            same='differing pixels '+r.stderr.strip()
        print(sub,n,same,flush=True)
unlock()
