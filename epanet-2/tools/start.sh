# start EPANET 2 (installed in the prefix) on :135 (run inside tools/box, after x.sh)
cd ~/work/epanet-2
exec bash scripts/run.sh bash -c 'cd "prefix/drive_c/Program Files (x86)/EPANET2" && wine explorer /desktop=ep,1024x768 Epanet2w.exe; wineserver -w'
