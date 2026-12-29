# make.sh NAME... : draw and save the named test drawings (command files from gen.py); run in the box
W=$HOME/work/zx-spectrum-cad
for n in "$@"; do mapfile -t A < $W/out/cmd.$n; bash $W/scripts/d.sh "${A[@]}"; mv $W/aa/$n.tzx $W/out/ && echo ok $n; done
