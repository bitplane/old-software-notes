import sys
B=['load blank.uvw/view','$$angular_units=grad','$$linear_units=edi']
base='line 20,30 120,30'
def two(q): return [f'create layer Second{q}', base, 'set current/layer Second', 'line 20,60 120,60']
def sty(q): return [f'create style Tall{q}', 'set current/style Tall', 'text 20,30 "ABC abc 123"']
def hat(p,extra='/scale=1'): return ['line 20,20 80,20 80,60 20,60 20,20', f'hatch/file=Hatch_Lib_One/pattern={p}{extra} 40,20']
def pen(q): return [f'create pen Red{q}','set current/pen Red',base]
D={}
D['b1']={
 'line-base':[base], 'line-end-moved':['line 20,30 120,60'], 'line-pen-colour1':pen('/color=1'), 'line-pen-colour6':pen('/color=6'),
 'line-pen-hardcolor':pen('/color=6/hardcolor=0F0'), 'line-palette':['set color 2 F00',base],
 'line-arrow-end':['line 20,30 120,30/toarrow'], 'line-arrow-start':['line 20,30/fromarrow 120,30'],
 'line-arrow-both':['line 20,30/fromarrow 120,30/toarrow'],
 'line-arrow-big':['$$arrow_length=10','$$arrow_angle=30','line 20,30/fromarrow 120,30/toarrow'],
 'layers-base':two(''),'layers-hidden':two('/nodisplay'),'layers-locked':two('/lock'),'layers-ghost':two('/ghost'),'layers-noplot':two('/noplot'),
}
D['b2']={
 'polyline-open':['line 20,20 60,80 100,30 140,90'], 'polyline-closed':['line 20,20 60,80 100,30 20,20'],
 'rectangle':['line 40,30 120,30 120,80 40,80 40,30'], 'hexagon':['line 130,70 115,95.981 85,95.981 70,70 85,44.019 115,44.019 130,70'],
 'line-zero-length':['line 100,70 100,70'], 'line-relative':['line 20,30 100,0/rel 0,50/rel'],
 'circle':['ellipse 100,70,30,30'], 'ellipse':['ellipse 100,70,50,20'], 'ellipse-rot30':['ellipse 100,70,50,20/rotate=30'],
 'arc-0-90':['ellipse 100,70,40,40/start=0/end=90'], 'arc-90-0':['ellipse 100,70,40,40/start=90/end=0'],
 'arc-300-60':['ellipse 100,70,40,40/start=300/end=60'], 'arc-ellipse-rot':['ellipse 100,70,50,20/start=0/end=135/rotate=30'],
}
D['b3']={
 'text-base':['text 20,30 "ABC abc 123"'], 'text-45deg':['text 20,30 "ABC abc 123"/rotate=45'], 'text-90deg':['text 100,30 "ABC abc 123"/rotate=90'],
 'text-height10':sty('/height=10'), 'text-slant20':sty('/height=10/slant=20'), 'text-aspect2':sty('/height=10/aspect=2'),
 'text-font-times':sty('/font=triplex_times/height=10'), 'text-font-gothic':sty('/font=english_gothic/height=10'),
 'text-handle5':['line 100,20 100,120','line 20,70 180,70','text 100,70 "handle"/handle=5'], 'text-handle1':['line 100,20 100,120','line 20,70 180,70','text 100,70 "handle"/handle=1'],
 'text-accents':['text 20,30 "\u00e9\u00e0\u00fc\u00f1\u00c5\u00d8 \u00b0\u00b1\u00b5"'], 'text-long':['text 2,70 "'+('0123456789'*12)+'"'],
 'text-empty':[base,'text 20,60 ""'], 'text-two-lines':['text 20,60 "First line"','text 20,45 "Second line"'],
}
D['b4']={
 'num-negative':['$$bound_x_min=-60','$$bound_x_max=80','$$bound_y_min=-40','$$bound_y_max=50','line -50,-30 -10,-5','line -50,40 60,-20'], 'num-large':['$$bound_x_max=700000','$$bound_y_max=700000','line 0,0 100000,70000','line 123456.789,1 1,654321.5'],
 'num-small':['line 10,10 10.001,10.0005','line 20,20 20.5,20.25','line 0.1,0.2 100.333333,70.666667'],
 'units-inch':['$$angular_units=rad','$$bound_x_max=8','$$bound_y_max=6','line 1,1 4,3','ellipse 3,3,1,0.5','text 1,4 "inches"'],
 'units-feet':['$$angular_units=degms','$$bound_x_max=8','$$bound_y_max=6','line 1,1 4,3','ellipse 3,3,1,0.5','text 1,4 "feet"'],
 'bounds-a3':['$$bound_x_max=420','$$bound_y_max=297','line 0,0 420,297','line 0,297 420,0'],
 'angle-radians':['$$linear_units=di','ellipse 100,70,40,40/start=0/end=1.5'],
 'angle-degrees':['ellipse 100,70,40,40/start=0/end=100'],
 'angle-gradians':['$$linear_units=mm','ellipse 100,70,40,40/start=0/end=100'],
 'fill-rectangle':['line 20,20 80,20 80,60 20,60 20,20','hatch/fill 40,20'],
 'fill-red':['create pen Red/color=6','set current/pen Red','line 20,20 80,20 80,60 20,60 20,20','hatch/fill 40,20'],
 'fill-circle':['ellipse 100,70,30,30','hatch/fill 130,70'],
 'fill-hole':['line 20,20 120,20 120,100 20,100 20,20','line 50,45 90,45 90,75 50,75 50,45','hatch/fill 70,20'],
 'hatch-grid':hat('Grid'), 'hatch-diagonal':hat('Diagonal_Lines'), 'hatch-grid-scale2':hat('Grid','/scale=2'), 'hatch-grid-rot45':hat('Grid','/scale=1/rotate=45'),
}
many=[]
for j in range(15):
    for i in range(20):
        x=5+i*9.5; y=5+j*9
        many.append(f'line {x:g},{y:g} {x+6:g},{y+6:g}' if (i+j)%3 else f'ellipse {x+3:g},{y+3:g},3,3')
D['b5']={
 'group-one':['create group Part','set current/group Part',base],
 'group-nested':['create group Outer','set current/group Outer','line 20,30 120,30','create group Inner','set current/group Inner','line 20,60 120,60'],
 'attr-unused':['create pen Spare/color=5','create layer Spare','create group Spare',base],
 'many-300':many,
 'everything':['create pen Red/color=6','create layer Notes','create group Part','$$arrow_length=5',
   'line 10,10 190,10 190,130 10,130 10,10','ellipse 50,90,25,25','ellipse 120,90,30,15/rotate=30','ellipse 160,60,15,15/start=0/end=180',
   'line 20,30 70,30','set current/group Part','set current/pen Red','line 80,30 120,30 120,60 80,60 80,30','hatch/fill 100,30',
   'set current/layer Notes','text 20,120 "Everything"','text 185,20 "up"/rotate=90','line 130,20 180,20 180,40 130,40 130,20','hatch/file=Hatch_Lib_One/pattern=Grid/scale=1 150,20'],
}
D['b3e']={'text-empty':D['b3'].pop('text-empty')}
D['b3a']={'text-accents':D['b3'].pop('text-accents')}
D['fix']={n:D[g][n] for g,n in [('b4','angle-degrees'),('b4','angle-gradians'),('b4','hatch-grid'),('b4','hatch-diagonal'),('b5','everything')]}
D['b6']={n:D['b4'][n] for n in ('num-negative','num-large','units-inch','units-feet')}
D['fix2']={n:D[g][n] for g,n in [('b1','layers-noplot'),('b4','fill-red'),('b5','group-one'),('b5','group-nested'),('b5','attr-unused'),('b5','everything'),('b3','text-font-times'),('b3','text-font-gothic')]}
for b,ds in D.items():
    out=[]
    for n,c in ds.items():
        assert len(n)<=21,n
        out+=B+c+[f'save {n}.uvw/view']
    open(f'UD_Disk1/Dialog/{b}.uucm','wb').write(('\n'.join(out)+'\n').encode('latin-1'))
    print(b,len(ds))
