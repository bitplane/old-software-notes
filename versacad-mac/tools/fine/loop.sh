# loop.sh N DISPLAY SCRIPT : in the box; run SCRIPT on machine N, with a fresh emulator after each trouble
I=~/work/versacad-mac/i$1; cd $I
for i in $(seq 40); do
  bash st.sh python3 ../scripts/$3.py && exit 0
  bash st.sh bash stop.sh all; sleep 2; bash st.sh bash start.sh 45; DISPLAY=:$2 xset s off; echo restarted
done
