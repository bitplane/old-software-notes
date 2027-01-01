# seam.sh NAME SEAMx1000 UNIT : write pp4.cfg in the program folder, restart, draft the semi-fitted blouse front and save it
cd ~/work/personal-patterns/scripts
P="../wine/drive_c/Program Files (x86)/PersonalPatterns/Personal Patterns 4 Deluxe Demo"
printf '%s\r\n%s\r\n10\r\n' $2 $3 > "$P/pp4.cfg"
bash restart.sh >/dev/null && python3 -B b7.py $1
