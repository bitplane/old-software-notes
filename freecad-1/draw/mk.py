#!/usr/bin/env python3
# mk.py - on the emulator machine: builds assemblies in freeCAD 1 step by step on the hidden display, with mouse and keys through fm. Use: from mk import *
import subprocess,os,time,sys
H=os.path.expanduser("~/work/freecad-1/"); FM=H+"tools/fm"
def fm(*a):
    r=subprocess.run([sys.executable,FM,*map(str,a)],capture_output=True,text=True)
    if r.returncode: raise SystemExit("fm %r: %s"%(a,r.stderr[-300:]))
    return r.stdout.strip()
def fresh_old():
    subprocess.run([H+"tools/fresh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); fm("up:900,900")
Z=80.0; O=(415,367)
def S(x,y): return "%d,%d"%(round(O[0]+Z*x),round(O[1]-Z*y))
def d(v):
    if isinstance(v,str): return v
    s=repr(float(v)); return s.replace("e",".0d" if "." not in s else "d") if "e" in s else s+"d"
def F(*v): return "F:"+",".join(d(x) if x is not None else "" for x in v)
def dlg(title=None,n=15):
    for _ in range(n):
        g=fm("dlg")
        if g!="None" and (not title or title in g): return g
        time.sleep(.2)
    raise SystemExit("no dialog %r: %s"%(title,g))
def nodlg(n=20):
    for _ in range(n):
        if fm("dlg")=="None": return
        time.sleep(.2)
    shot("stuck"); raise SystemExit("a dialog stays: "+fm("dlg"))
def ok(): fm("k:Return","w:.5"); nodlg()
def new(name=None): fm("File/New/Assembly","w:.5"); dlg(); (fm("t:"+name) if name else 0); ok()
def plane(p): fm("Select/Plane/"+p,"w:.2")
XY,XZ,YZ="X right Y up","X right Z down","Y up Z left"
def part(p=XY,name=None,sketch=True):
    fm("Select/Assembly/0"); plane(p); fm("Insert/Part/New","w:.5"); dlg(); (fm("t:"+name) if name else 0); ok()
    if sketch: fm("Insert/Sketch","w:.5"); dlg(); (fm("t:"+name+"Sketch") if name else 0); ok()
def shape(kind,vals,a=(1.0,1.0),b=(1.8,1.9),at=None):
    fm("Draw/"+kind,"w:.3","drag:%s:%s"%(S(*a),S(*b)),"w:.4"); P=at or ((a[0]+b[0])/2,(a[1]+b[1])/2)
    fm("pop:%s:Edit"%S(*P),"w:.4"); dlg("Dialog"); fm(F(*vals),"k:Tab","w:.2"); ok()
def rect(ox,oy,lx,ly,rot=0): shape("Rectangle",(ox,oy,rot,lx,ly))
def extrude(z0,z1): fm("Insert/Feature/Extrusion","w:.6"); fm("t:"+d(z0),"k:Tab","t:"+d(z1),"k:Tab"); ok(); time.sleep(.4)
def density(i,v): fm("Dynamic/Mass/%d"%i,"w:.6"); dlg("Mass"); fm("k:Tab","k:Tab","k:Tab","w:.2","t:"+d(v),"k:Tab"); ok()
def amarker(p=XY,pos=(0,0,0),ang=(0,0,0),at=(0,0)):  # marker on the assembly; at = where the marker shows (its corner), to reach its menu
    fm("Select/Assembly/0"); plane(p); fm("Insert/Marker","w:.5"); dlg(); ok(); setm(at,pos,ang)
def fmarker(face,at,pos=(0,0,0),ang=(0,0,0)):  # marker on the face under screen place face
    fm("%s"%S(*face),"w:.3","Insert/Marker","w:.5"); dlg(); ok(); setm(at,pos,ang)
def setm(at,pos,ang):
    if any(pos) or any(ang): fm("pop:%s:MAngle"%off(at),"w:.4"); dlg("Marker"); fm(F(*pos,*ang),"k:Tab"); ok()
def off(at): X,Y=map(int,S(*at).split(",")); return "%d,%d"%(X+8,Y)
def partpos(at,pos,ang): fm("pop:%s:Angle"%S(*at),"w:.4"); dlg("Part"); fm(F(*pos,*ang),"k:Tab"); ok()
def velocity(at,v,w): fm("pop:%s:Velocity"%S(*at),"w:.4"); dlg("Velocity"); fm(F(*v,*w),"k:Tab"); ok()
def joint(kind,a,b,menu="Kinematic/Joint/"): fm(menu+kind,"w:.2","drag:%s:%s:%s"%(S(*a),S((a[0]+b[0])/2,(a[1]+b[1])/2),S(*b)),"w:.6"); dlg(); fm("k:Return","w:.6")
def motion(kind,at): fm("Kinematic/Motion/"+kind,"w:.2",S(*at),"w:.6"); dlg(); fm("k:Return","w:.7"); dlg()
def save(name): fm("File/Save As","w:.8"); dlg(); fm("t:c:\\new\\"+name+".asm","k:Return","w:1.2"); nodlg()
def open_(name,d=None): d=d or ("new" if os.path.exists(H+"pfx/drive_c/new/"+name+".asm") else "work"); fm("File/Open/Assembly","w:.8"); dlg(); fm("t:c:\\"+d+"\\"+name+".asm","k:Return","w:2"); nodlg()
def shot(name): fm("shot:"+name)
def sim(kind,start,end,step,*more):
    fm("Simulation/"+kind,"w:.7"); dlg(); fm("k:Down","k:Down","w:.2","k:Return","w:.8"); dlg("Simulation"); fm(F(start,end,step,"1.0d-9","1.0d","1.0d-6"))

def each(*fs):  # run several drawings; one that fails doesn't stop the others
    for f in fs:
        try: f(); print("ok",f.__name__,flush=True)
        except BaseException as e: print("FAILED",f.__name__,e,flush=True); shot("fail_"+f.__name__); fresh()
def usermass(i,*v):  # origin 3, z axis 3, vector in the xz plane 3, mass, Jxx, Jyy, Jzz
    fm("Dynamic/Mass/%d"%i,"w:.6"); g=dlg("Mass"); fm("dn:329,105","w:.4","up:329,105","w:.4","dn:370,105","w:.4","up:370,105","w:.5"); fm(F(*v),"w:.2")
def fresh():
    subprocess.run(["bash",H+"s/fresh.sh"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); fm("up:900,900")
