# chk.sh NAME : what is on disk (run in box)
cd ~/work/inquire-design
d=wineprefix/drive_c/t
(cd $d/.$1; for f in Graphics/*.iv Projects/*.proj; do echo "  $(stat -c '%y' $f | cut -c12-19) $(md5sum $f | cut -c1-8) $(stat -c %s $f) $f"; done; echo "  milestones: $(tr '\n' ' ' <milestones)")
python3 -I scripts/readproj.py $d/$1.ipf 2>&1 | grep -iE "point|bbox|box|x |object|iv" | head -8
