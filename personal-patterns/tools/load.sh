# load.sh FILE : restart the Deluxe and load C:\TD\FILE
cd "$HOME/tmp/oc-try-personal-patterns/scripts"
sh restart.sh >/dev/null || exit 1
python3 pp.py click 367 400; sleep 1; python3 pp.py type "C:\\TD\\$1"; python3 pp.py key Return; sleep 1.5
