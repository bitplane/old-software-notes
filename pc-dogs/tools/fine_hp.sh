# fine_hp.sh NAMES - inside the box: HPGL.EXE sends c/DRAWINGS/NAME.PLT to the serial port, kept as hp/NAME.HP. No display.
cd ~/work/pc-dogs
S=${SANDBOX:-tools/sandbox}; W=$PWD
for n in "$@"; do
  printf 'C:\\DRAWINGS\\%s.PLT\r\n\r\n\r\n' $n > c/PCDOGS/A.TXT
  timeout 90 $S $W -- env SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy dosbox-x -conf $W/tools/dc.conf -set "cpu cycles=fixed 20000" -set "serial serial1=file file:$W/hp/$n.HP" -c "mount c $W/c" -c "c:" -c "cd \\pcdogs" -c "hpgl < a.txt > a.log" -c "choice /n /t:y,3 >nul" -c "exit" > hpdos.log 2>&1
  echo $n $? $(stat -c %s hp/$n.HP 2>/dev/null)
done
