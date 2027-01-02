"""reopen.py NAME.EXT... : load each file in MaxonCAD, zoom to it, check the title, save a picture."""
from mx import *
from PIL import Image
boxes=json.load(open(J+'/check/boxes.json'))
OUT=J+'/results-pictures'; os.makedirs(OUT,exist_ok=True)
for fn in sys.argv[1:]:
    t0=time.time(); name=fn.rsplit('.',1)[0]
    try:
        dl('ld','Laden')
        if not seen('Work:'): field(*lab('Pfad',90),'Work:',enter=True); time.sleep(.5)
        field(*lab('Name',90),fn); button('Laden',wait=.5)
        for i in range(200):
            open_=seen('Zeichnung laden')
            if not open_ and fn in ' '.join(txt((0,20,560,46))): break
            if 'Ok' in txt() or 'OK' in txt(): print('MESSAGE',fn,txt()[:30]); shot('msg-'+fn); button('Ok' if 'Ok' in txt() else 'OK',wait=1.0)
            pass
            time.sleep(.4)
        else: raise SystemExit('not loaded '+fn+' '+str(txt()[:30]))
        time.sleep(.8)
        x0,y0,x1,y1=boxes[name]; cx,cy=(x0+x1)/2,(y0+y1)/2
        hw=max((x1-x0)/2*1.15,(y1-y0)/2*1.15*1.4,12); hh=hw/1.4
        cmd('z',.4); pt(round(cx,2),round(cy,2)); pt(round(cx+hw,2),round(cy-hh,2)); time.sleep(.4); cmd('k1',.3); cmd('x',1.0); mv(620,250); time.sleep(.6)
        shot('re'); im=Image.open(J+'/amiga/shots/re.png').crop((0,44,1064,988)).resize((532,472),0).convert('RGB')
        im.quantize(16,dither=0).save(f'{OUT}/{fn}.png',optimize=True)
        print('OK',fn,int(time.time()-t0),'s',flush=True); close()
    except BaseException as e:
        print('FAIL',fn,str(e)[:200],flush=True); shot('fail-re-'+fn)
        try:
            if seen('Abbruch'): button('Abbruch',wait=1.0)
            key('Return'); cmd('l1')
            if title(): close()
        except BaseException as e2: print('recover failed',e2)
        if seen('Zeichnung laden'): raise SystemExit('stuck in load dialog')
        if seen('Workbench'): raise SystemExit('program gone')
