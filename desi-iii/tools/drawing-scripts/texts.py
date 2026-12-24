def style(size=None,font=None,way=None):
    s.window(s.top('text'),37,'TEXT'); time.sleep(.4)
    for f,v in (('Size',size),('Font',font),('Direction',way)):
        if v:
            y=[t for t in s.rows()[0] if same(t[0],f)][0][2]
            if any(same(t[0],v) for t in s.rows()[0] if abs(t[2]-y)<5): continue
            s.field(f); time.sleep(.5); s.pick(v,nth=0,scroll=True) if not where() else 0; time.sleep(.5)
    s.ok(); time.sleep(.4)
ys=[70,90,110,130,150,170,195,225,260]
for i,(n,y) in enumerate(zip((1,2,4,5,6,7,8,9,10),ys)): style(f'{n}:'); s.write(50,y,f'Size {n}')
step('sizes'); shot('t2')
style('5:','Oblique'); s.write(50,300,'Oblique 5')
for a,x,y in (('90',300,50),('180',450,60),('270',330,150)): style(None,'Roman',a); s.write(x,y,'Way '+a)
style(None,None,'0')
for i,z in enumerate((1,2,3,4,5,6,7,8,9)): s.write(400+(i%3)*60,180+(i//3)*30,f'Z{z}',z)
for i,z in enumerate((11,12,13,14,16,17,18,19)): s.write(400+(i%3)*60,280+(i//3)*30,f'Z{z}',z)
s.write(50,350,'Under_'); s.write(50,370,'A b C 1/2 + - ( ) .');
step('zones'); shot('t3'); both('Texts')
