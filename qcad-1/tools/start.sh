# start QCad 1.4.7 (woody i386 libraries in $W/root) with no network: tools/box bash start.sh [file.dxf]
N=${N:-137}; W=${W:-$HOME/work/qcad-1}; here=$(dirname "$(readlink -f "$0")")
N=$N W=$W bash $here/x.sh
mkdir -p $W/draw $W/home; cd $W
# tools/sandbox cannot hold a chroot (no nested user namespaces), so bwrap does its job here
# no --die-with-parent: QCad would die when the tools/box call ends
setsid bwrap --unshare-all --new-session \
  --bind $W/root / --proc /proc --dev /dev --tmpfs /tmp \
  --ro-bind /tmp/.X11-unix /tmp/.X11-unix --bind $W/home /home/user --bind $W/draw /draw \
  --clearenv --setenv DISPLAY :$N --setenv HOME /home/user --setenv USER user --setenv LANG C --setenv LD_LIBRARY_PATH /usr/X11R6/lib:/usr/lib:/lib \
  --setenv PATH /usr/bin:/bin --chdir /draw -- /usr/bin/qcad "$@" >$W/run/qcad.log 2>&1 &
echo $! >$W/run/qcad.pid
sleep 5
cat $W/run/qcad.log
DISPLAY=:$N import -window root $W/run/shot.png
