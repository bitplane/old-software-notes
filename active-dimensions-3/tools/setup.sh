. "$(dirname "$0")/env.sh"
cd $W
mkdir -p app files shots
python3 -I -c 'import zipfile,sys; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])' $W/dl/ad3cad22.zip $W/app
setsid Xvfb :197 -screen 0 1024x768x24 -nolisten tcp -extension GLX > xvfb.log 2>&1 &
echo $! > xvfb.pid; sleep 2
setsid openbox > openbox.log 2>&1 &
echo $! > openbox.pid; sleep 1
timeout 120 $WS/tools/sandbox --display 197 $W -- sh -c 'wineboot -i >wineboot.log 2>&1; wineserver -w'
rm -f wine/dosdevices/d:; ln -s ../../files wine/dosdevices/d:
cp app/*.ad3 app/"Outline Tutorial.bmp" files/
