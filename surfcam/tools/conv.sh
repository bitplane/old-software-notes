# conv.sh NAME... - in the maker's utility on screen: c:\n\NAME.igs -> NAME.dsn, report picture shots/rNAME.png
cd ~/work/surfcam; export PATH=$PWD/tools:$PATH DISPLAY=:525; pz -r >/dev/null
for n in "$@"; do m k:Escape w:.3 k:alt+d w:.3 k:r w:.3 k:i w:.8 "t:c:\\n\\$n.igs" k:Tab w:.2 k:Tab "t:c:\\n\\$n.dsn" k:alt+a w:1.5; import -display :525 -window root -crop 640x430+150+120 +repage -resize 400x300 +dither -colors 16 shots/r$n.png; m k:Return w:.3; [ -f box/pfx/drive_c/n/$n.dsn ] && echo "ok $n $(stat -c %s box/pfx/drive_c/n/$n.dsn)" || echo "NO $n"; done
pz >/dev/null
