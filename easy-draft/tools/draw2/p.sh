cd ~/work/easy-draft-data && export DISPLAY=:203
bash start.sh H && python3 st.py && timeout 110 python3 p.py DISKFT DISKIN
bash start.sh H && python3 st.py && timeout 90 python3 p.py BOX
bash start.sh H && python3 st.py && timeout 90 python3 p.py BOXFILL
bash start.sh H && python3 st.py && timeout 90 python3 p.py BOXFILL2
bash start.sh H && python3 st.py && timeout 90 python3 p.py NOPAINT
tr '\r\n' ' ' < c/H/DRAW.DAT; echo; echo ALLDONE
