import os,sys,time,shutil
exec(open(os.path.expanduser('~/work/3d-zeichnen-atari-data/s2/lib.py')).read())
exec(open(W+'/s2/recipes.py').read())
POS={'default':'DEF','al120':'AL120','al60':'AL60','al95':'AL95','be65':'BE65','be-minus25':'BEM25','be395':'BE395','ga30':'GA30','ga-minus30':'GAM30',
 'ph40':'PH40','ph-minus20':'PHM20','xv-190':'XVP','xv-280':'XV10','yv870':'YVP','zv230':'ZVP','view1':'V1','view2':'V2','view3':'V3','view4':'V4'}
T0=time.time(); SP,LP=(80,155),(80,139)
os.makedirs(R+'/pic2',exist_ok=True); done=set(os.listdir(R+'/pic2'))
def count(n): return int(open(path(RECIPES[n][0]+'.CRD')).read().split()[0])
todo=[n+'.crd' for n in sorted(RECIPES,key=count)] if sys.argv[1]=='crd' else [n+'.po' for n in POS]
first=True
for f in todo:
    if f.replace('.','_')+'.png' in done: continue
    if time.time()-T0>510: break
    n,ext=f.rsplit('.',1)
    if ext=='crd':
        src=RECIPES[n][0]+'.CRD'; load(src); w(20 if n=='many' else 0); shot('pic_tmp'); got=save('CHK.CRD')
    else:
        if first: load('BOX.CRD'); first=False
        src=POS[n]+'.PO'; load(src,menu=LP); shot('pic_tmp'); got=save('CHK.PO',SP)
    same=open(path(src),'rb').read()==open(path('CHK.'+ext),'rb').read()
    if same: shutil.copy(R+'/shots/pic_tmp.png',R+'/pic2/'+f.replace('.','_')+'.png')
    print(f,'same' if same else 'DIFFERENT '+' '.join(got)[:200],flush=True)
print('left',len([f for f in todo if f.replace('.','_')+'.png' not in os.listdir(R+'/pic2')]))
