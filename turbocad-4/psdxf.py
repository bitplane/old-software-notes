"""psdxf.py TEMPLATE.dxf OUTDIR - write our three source DXFs (AutoCAD R12). TEMPLATE is any DXF that TurboCAD wrote: its header and tables are kept.
model-only: a line, a circle, another line and a text, all in model space. paper: the last two have group 67 = 1 (paper space).
paper-mview: paper, plus one AutoCAD VIEWPORT in paper space that shows the model at half size."""
import sys
def g(*a): return ''.join('%3d\r\n%s\r\n' % (a[i], a[i+1]) for i in range(0, len(a), 2))
t = open(sys.argv[1], newline='').read(); t = t[:t.index('ENTITIES\r\n')+10]
assert '$TILEMODE\r\n  70\r\n1\r\n' in t
def make(name, ps, mview):
    p = (67, 1) if ps else ()
    o = t.replace('$TILEMODE\r\n  70\r\n1\r\n', '$TILEMODE\r\n  70\r\n%d\r\n' % (0 if ps else 1))
    o += g(0,'LINE',8,'0',10,1.0,20,1.0,30,0.0,11,4.0,21,3.0,31,0.0)
    o += g(0,'CIRCLE',8,'0',10,6.0,20,5.0,30,0.0,40,1.5)
    o += g(0,'LINE',8,'0',*p,10,4.0,20,7.0,30,0.0,11,8.0,21,7.0,31,0.0)
    o += g(0,'TEXT',8,'0',*p,10,4.0,20,6.5,30,0.0,40,0.3,1,'Paper only')
    if mview:  # centre 2.5,5, 4 x 3; view centre 4,3.5, view height 6
        o += g(0,'VIEWPORT',8,'0',67,1,10,2.5,20,5.0,30,0.0,40,4.0,41,3.0,68,2,69,2,1001,'ACAD',1000,'MVIEW',1002,'{',1070,16,
            1010,0.0,1020,0.0,1030,0.0,1010,0.0,1020,0.0,1030,1.0,1040,0.0,1040,6.0,1040,4.0,1040,3.5,1040,50.0,1040,0.0,1040,0.0,
            1040,0.0,1040,0.0,1070,0,1070,100,1070,1,1070,3,1070,0,1070,0,1070,0,1070,0,1040,0.0,1040,0.0,1040,0.0,1040,0.5,1040,0.5,1040,0.5,1040,0.5,1070,0,
            1002,'{',1002,'}',1002,'}')
    o += g(0,'ENDSEC',0,'EOF')
    open('%s/%s.dxf' % (sys.argv[2], name), 'w', newline='').write(o)
make('src-model-only', False, False); make('src-paper', True, False); make('src-paper-mview', True, True)
