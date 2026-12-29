# setup.sh - build the work folder W from nothing: emulator, program, documents, drawings, start file. Run in the box.
. "$(dirname "$0")/env.sh"; S=$SHOP/programs/3d-editor/setup; O=$SHOP/programs/risccad-demo
mkdir -p $W/tools $W/shots $W/unz; cp $(dirname "$0")/* $W/tools/; cp -a $S/work/rpc $W/; cp -a $S/root $W/
H=$W/rpc/hostfs; mkdir -p $H/Work $H/RiscCAD
for z in DOCS.ZIP demo.zip trek.zip; do python3 -I $W/tools/roszip.py $O/original/$z $W/unz/${z%.*}; done
cp -a $W/unz/demo/. $H/RiscCAD/; cp -a $W/unz/DOCS/Docs $H/RiscCAD/; cp -a $W/unz/trek/. $H/RiscCAD/Drawings/
rm -f "$H/!Boot/Choices/Boot/Tasks/Start3D,feb"
printf 'WimpMode X1024 Y768 C16M\nFiler_OpenDir HostFS::HostFS.$.Work 100 500 700 500\nFiler_OpenDir HostFS::HostFS.$.RiscCAD.Drawings 900 500 900 700\nFiler_Boot HostFS::HostFS.$.RiscCAD.!Library\nFiler_Boot HostFS::HostFS.$.RiscCAD.!Templates\nFiler_Boot HostFS::HostFS.$.RiscCAD.!Patterns\nFiler_Boot HostFS::HostFS.$.RiscCAD.!RiscCAD\nFiler_Run HostFS::HostFS.$.RiscCAD.!RiscCAD\n' > "$H/!Boot/Choices/Boot/Tasks/StartCAD,feb"
python3 -I $W/tools/mkimport.py $W/unz/import
cp $W/unz/import/shapes.dxf "$H/Work/shapesdxf,dea"; cp $W/unz/import/shapes.draw "$H/Work/shapesdraw,aff"
