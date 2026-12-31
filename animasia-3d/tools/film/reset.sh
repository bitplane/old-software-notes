# fresh disks, start MAME, boot to the Finder and start Animasia
W=~/work/animasia-3d
bash $W/scripts/dn.sh >/dev/null
cp $W/run/sys.orig $W/run/sys.po; cp "$W/unz/Animasia 3D (1994)(Animasia)(Disk 1 of 4).2mg" $W/run/anim.2mg; cp $W/run/data5.orig $W/run/data5.po
bash $W/scripts/up.sh
bash $W/scripts/q.sh $W/film/boot.steps 250
