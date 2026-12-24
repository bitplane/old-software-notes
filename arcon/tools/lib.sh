# lib.sh - helpers, to be sourced: hv = words that hover over cells of a fly-out and save the status line; px = plan centimetres to screen
cd $HOME/tmp/next-cad-learn
hv(){ local y=$1; shift; echo "dn:20,$y w:.2 m:24,$((y+4)) w:.1 m:28,$((y+8)) w:.6"; for p in "$@"; do i=$((i+1)); echo "m:$p w:.35 st:h$i"; done; echo "up:700,738 w:.2 k:Escape"; }
px(){ python3 -c "import sys
for a in sys.argv[1:]:
    x,y=a.split(','); print('%d,%d'%(round(171.4+float(x)*.31873),round(630.4-float(y)*.31873)),end=' w:.25 ')" "$@"; }
NEW="new"
V3="197,63 w:5"; V2="185,63 w:3"
ex(){ echo "28,41 w:.5 66,258 w:.6 m:120,258 w:.1 m:200,258 w:.1 m:260,258 w:.2 m:262,$1 w:.2 262,$1 w:2"; }   # 258 EMF, 275 VRML, 292 MB, 309 HPGL, 326 DXF, 343 PCF
f_(){ echo "k:End k:shift+Home" 't:c:\work\'"$1" k:Return w:${2:-2.5}; }
XP(){ echo $(ex 275) $(f_ $1.wrl 4) $(ex 292) $(f_ $1.mba) $(ex 309) $(f_ $1.hpg) $(ex 326) $(f_ $1.dxf) w:1.5 $(ex 258) $(f_ $1.emf); }  # every export, from the plan
W="20,122 w:.2 m:60,60 w:.3 49,122 w:.5"   # wall tool, several walls in a row
FO(){ echo newq 'd:485,417' F:$1 'd:485,462' F:$2 'd:485,495' F:$3 'd:485,527' F:$4 'd:485,575' F:$5 657,248 w:2; }  # new project: storey height, floor space, ceiling, suspended, above ground
SW="m:60,60 w:.3 49,146 w:.4"  # single wall mode
D(){ echo "20,192 w:.3 r:20,192 w:1.2 F:$1 694,192 w:.8 m:60,60 w:.3"; }   # door width,height,sill (elevator door dialog)
WN(){ echo "20,215 w:.3 r:20,215 w:1.2 F:$1 749,246 w:.8 m:60,60 w:.3"; }  # window width,height,height above floor
E3="28,41 w:.5 60,288 w:.6 m:120,288 w:.1 m:200,288 w:.1 m:262,288 w:.2 262,288 w:2"  # VRML export from the 3D view
XQ(){ echo $(ex 292) $(f_ $1.mba) $(ex 309) $(f_ $1.hpg) $(ex 326) $(f_ $1.dxf) w:1.5 $(ex 258) $(f_ $1.emf); }  # all but VRML
sl () 
{ 
    echo "dn:$1,$2";
    python3 -c "
a,b,c,d=map(int,'$1 $2 $3 $4'.split())
for i in [.01,.02,.04,.08,.15,.25,.4,.55,.7,.85,.95,1,1]: print('m:%d,%d w:.12'%(a+(c-a)*i,b+(d-b)*i),end=' ')";
    echo "w:.4 shot:drag up:$3,$4 w:1.5"
}
OP(){ echo "k:alt+f w:.5 k:o w:1.5 $(f_ $1.acp 3)"; }   # open (nothing unsaved)
OP(){ echo "42,63 w:2 $(f_ $1.acp 3)"; }
pu(){ python3 - "$@" <<'P'
import sys
for p in sys.argv[1:]:
    x,y=map(float,p.split(',')); print('%d,%d'%(round(166.6+x*.31873),round(626.7-y*.31873)),end=' ')
P
}   # where nothing snaps to the grid (doors in thin walls, choosing things)
sh3(){ python3 -c "
import sys
print(' '.join('%d,%d w:.25'%(int(a.split(',')[0])+2,int(a.split(',')[1])+15) for a in sys.argv[1:] if ',' in a))" "$@"; }   # px/pu after coming back from the 3D view: sh3 $(px ...)
