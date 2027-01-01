# desc.py FILE... : one compact line per part, marker, joint, force in each file (freeCAD 1)
import sys,math,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import freecad1 as F
g=lambda v: ','.join('%.6g'%x for x in v)
def angles(A):  # Rx.Ry.Rz
    y=math.asin(max(-1,min(1,A[0][2]))); 
    if abs(A[0][2])<1-1e-9: x=math.atan2(-A[1][2],A[2][2]); z=math.atan2(-A[0][1],A[0][0])
    else: x=math.atan2(A[2][1],A[1][1]); z=0
    return g([round(math.degrees(a),4)+0 for a in (x,y,z)])
def pl(f): return '@%s a%s'%(g(f['rFfF']),angles(f['aAFf']))
def mk(m): return '%s[%s]'%(F.name(m),pl(m['refFrame']))
def items(v): return F.items(v)
def show(path):
    b=F.read(path); r=b.root; out=['%s: %r'%(os.path.basename(path)[:-4],F.name(r))]
    for p in items(r['anyParts']):
        s=' P %r %s'%(F.name(p),pl(p['refFrame']))
        for ft in items(p['featureOrder']['features']) if p['featureOrder'] else []:
            if ft.name!='GEOExtrudedFeature': s+=' [%s]'%ft.name
            else: s+=' z %s..%s'%(g([ft['zStart']]),g([ft['zEnd']]))
            sk=ft['sketch'] if ft.name=='GEOExtrudedFeature' else ft['feature']['sketch']
            if sk:
                s+=' sk%s'%pl(sk['refFrame'])
                gr=sk['graphics']
                for o in F.items(gr):
                    d=(o['xLength'],o['yLength']) if o.name=='GEORectangle' else (o['xRadius'],o['yRadius'])
                    s+=' %s(%s)%s'%(o.name[3:6],g(d),pl(o['refFrame']))
        sm=p['solidModel']
        if sm: s+=' V%.6g n%d/%d/%d'%(sm['momentsOfVolume']['m1'],len(items(sm['vertexs'])),len(items(sm['edges'])),len(items(sm['faces'])))
        m=F.ev(p,'getMassMarker')
        if m: s+=' m%.6g rho%.6g'%(m['mass'],m['density'])
        fr=p['refFrame']
        for k in ('getvOfO','getomeOfO'):
            v=F.ev(fr,k)
            if v is not None: s+=' %s=%s'%(k[3:6],g(v))
        out.append(s)
        for m in items(p['markers']): out.append('   m '+mk(m))
    for m in items(r['markers']): out.append(' m '+mk(m))
    for c in items(r['constraintSets']):
        s=' J %s %r %s>%s'%(c.name[3:],F.name(c),F.name(c['markerI']),F.name(c['markerJ']))
        for k in ('phiIJ','zIJ'):
            if c.name.endswith('Motion') and c[k] is not None: s+=' %s=%s'%(k,F.function(c[k]))
        out.append(s)
    for c in items(F.ev(r,'getForcesTorques') or []):
        s=' F %s %r %s>%s'%(c.name[3:],F.name(c),F.name(c['markerI']),F.name(c['markerJ']))
        for k in ('setLength','setForce','setAngle','setTorque','stiffness','damping'):
            if k in c.v: s+=' %s=%s'%(k,g([c[k]]) if isinstance(c[k],float) else c[k])
        for k in ('aFIeKe','aTIeKe'):
            if k in c.v and 'General' in c.name: s+=' %s=%s'%(k,[F.function(x) for x in items(c[k])])
        out.append(s)
    gv=F.ev(r,'getGravity')
    if gv: out.append(' G %s'%g(gv['gXYZ']))
    t=F.ev(r,'getTimeSeries')
    if t is not None: out.append(' T start %g stop %g step %g'%(t['start'],t['stop'],t['step']))
    a=F.ev(r,'getAnimationData')
    if a: out.append(' A n%s cur%s %s..%s fwd%s fps%s'%(a['nframe'],a['icurrent'],a['istart'],a['iend'],a['isForward'],a['framesPerSecond']))
    sd=F.ev(r,'getSimulationData')
    if sd: out.append(' S t %g..%g out %g h %g..%g tol %g'%(sd['tstart'],sd['tend'],sd['hout'],sd['hmin'],sd['hmax'],sd['corAbsTol']))
    return '\n'.join(out)
if __name__=='__main__':
    for f in sys.argv[1:]:
        try: print(show(f))
        except Exception as e: print(f,'ERR',repr(e))
