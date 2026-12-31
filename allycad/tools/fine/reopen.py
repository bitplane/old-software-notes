# in the box: reopen.py OUTDIR NAME... : in a fresh AllyCAD open C:\out\NAME.drg, zoom all, draw hatches, crop the drawing to OUTDIR/NAME.png
import os,subprocess,sys,time
C=os.path.expanduser('~/work/allycad/prefix/drive_c'); sh=lambda *a: subprocess.run(a,capture_output=True,text=True).stdout.strip()
sub,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
for n in sys.argv[3:]:
    ext={'dos':'drg','out':'drg'}.get(sub,sub); src=f'C:\\{sub}\\{n}.{ext}'
    m=[]
    if os.path.exists(f'{C}/out/{n.upper()}.GEO') and sub=='out': m.append(f'LOADGEOM "C:\\out\\{n}.geo"')
    if not n.startswith('geometry'): m.append('ZOOM "A"')
    if any(k in n for k in ('hatch','solid','front','everything')): m.append('PLOTHAT')
    open(f'{C}/f/zz.mac','w',newline='\r\n').write('\n'.join(m)+'\n')
    typ=lambda t: (sh('xdotool','type','--delay','12',t), sh('xdotool','key','Return'))
    sh('xdotool','key','Escape'); sh('xdotool','mousemove','70','102','click','1'); time.sleep(1); typ(src); time.sleep(.8)
    if sub in ('dxf','dwg'):
        time.sleep(1.5)
        for q in (1,2): sh('xdotool','mousemove','570','545','click','1'); time.sleep(1.5)
    ok='';box=''
    for i in range(24):
        w=sh('xdotool','getactivewindow','getwindowname')
        if n.upper() in w.upper(): ok=w; break
        if 'AllyCAD' not in w: box+=f'[{w}]'; sh('import','-window','root',f'{out}/box-{n}.png'); sh('xdotool','key','Return')
        time.sleep(.25)
    sh('xdotool','mousemove','180','73','click','1'); time.sleep(.15); sh('xdotool','key','ctrl+a'); typ('EXEC "C:\\f\\zz.mac"')
    sh('xdotool','mousemove','700','20'); time.sleep(1.2)
    sh('import','-window','root','-crop','843x553+108+142','+repage','-colors','24',f'{out}/{n}.png')
    print(n,'OK' if ok else 'NOT SEEN',ok[-60:],box,flush=True)
