# build the woody i386 root folder once (downloads from archive.debian.org): tools/box bash <this>
set -e
W=${W:-~/work/qcad-1}; here=$(dirname "$(readlink -f "$0")")
mkdir -p $W/unpack $W/debs $W/root $W/draw $W/home $W/run
cp ${SHOP:-$(dirname "$(readlink -f "$0")")/../../../../..}/programs/qcad-1/original/qcad_1.4.7-2_i386.deb $W/unpack/
cd $W
python3 -I "$here/getlibs.py" debs
for f in debs/*.deb unpack/qcad_*.deb; do dpkg-deb --fsys-tarfile "$f" | tar -x -C root --keep-directory-symlink; done
mkdir -p root/tmp/.X11-unix root/draw root/home/user root/proc root/dev
