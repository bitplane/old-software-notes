import os,shutil,subprocess,io,sys
from PIL import Image, ImageChops
sys.path.insert(0,'pub/tools');import kompas as K
flat='line line-styles line-endless points circle arc arc-cw ellipse ellipse-arc polyline polyline-closed rectangle rectangle-centre polygon bezier bezier-closed nurbs contour equidistant hatch hatch-hole hatch-styles fill macro layers centre-mark axis-line text text-turned text-paragraph text-styles dim-linear dim-stacked dim-arrows dim-diameter dim-radius dim-angle dim-height roughness leader-position cut-line view-arrow'.split()
sheets='sheet-a3 sheet-a4-type0 sheet-a4-type14 sheet-line sheet-views sheet-marks sheet-local rail-bracket rail-bracket-section'.split()
solids='rail-bracket solid-box solid-plate solid-turned solid-ball solid-ring solid-draft solid-thin solid-add-cut solid-fillet solid-chamfer solid-shell solid-pattern solid-colour solid-loft solid-spring solid-mirror-all solid-face-draft solid-rib solid-cut-plane solid-thread solid-two'.split()
rest='line2 line3 line-s2 dim-one dim-one-b point empty solid-box-15 solid-cylinder solid-middle solid-clip solid-plane solid-sketch solid-empty solid-turned-part solid-pattern-round solid-mirror sheet-a4 marks-base'.split()
D='pub/data/'
def trim(im,pad=6):
    im=im.convert('RGB'); b=ImageChops.difference(im,Image.new('RGB',im.size,(255,255,255))).getbbox()
    if not b: return im
    return im.crop((max(0,b[0]-pad),max(0,b[1]-pad),min(im.width,b[2]+pad),min(im.height,b[3]+pad)))
tot=0
for n,e in [(n,'frw') for n in flat]+[(n,'cdw') for n in sheets]+[(n,'m3d') for n in solids]:
    f=n+'.'+e; shutil.copyfile('new/'+f,D+f); tot+=os.path.getsize('new/'+f)
    if e=='m3d':
        im=Image.open('shots/p-%s.png'%n).convert('RGB'); px=im.load()
        # the blue title bar of the document window
        rows=[y for y in range(125,520) if px[(900,y)[0] if False else 700,y]==(49,153,255) or (px[700,y][0]<80 and px[700,y][2]>240 and 130<px[700,y][1]<170)]
        y0=rows[-1]+1; xs=[x for x in range(30,900) if px[x,rows[len(rows)//2]][2]>240 and px[x,rows[len(rows)//2]][0]<80]
        x0=xs[0]; v=im.crop((x0+212,y0+8,x0+790,min(y0+358,700))); out=D+'screen/%s-part.png'%n if n=='rail-bracket' else D+'screen/%s.png'%n
        trim(v).quantize(32).save(out,optimize=True)
    else:
        subprocess.run([sys.executable,'-I','pub/tools/kompas.py','-v','w/v.tif','new/'+f],capture_output=True)
        trim(Image.open('w/v.tif')).quantize(32).save(D+'screen/%s.png'%n,optimize=True)
print(len(flat),len(sheets),len(solids),tot, sum(os.path.getsize(D+'screen/'+x) for x in os.listdir(D+'screen')))
for n in rest:
    for e in 'frw','cdw','m3d':
        if os.path.exists('new/%s.%s'%(n,e)): shutil.copyfile('new/%s.%s'%(n,e),'pub/notes/drawings/%s.%s'%(n,e))
