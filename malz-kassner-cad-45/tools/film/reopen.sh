# tools/box bash .../tools/reopen.sh : restart the program, open the saved drawing, screenshot
W=$(cd "$(dirname "$0")/.." && pwd); X=$W/tools/x
bash $W/tools/stop.sh app; sleep 2
bash $W/tools/start.sh; sleep 20
bash $X 'c 671 400' 'w 2' 'c 828 15' 'w 2' 'c 1137 505' 'w 1' 'c 150 37' 'w 1' 'c 153 220' 'w 1' 'c 366 237' 'w 2' 'd 655 230' 'k End' 'k shift+Home' 't 176' 'c 576 543' 'w 2' 'm 700 450' 'k ctrl+o' 'w 2' 'k End' 'k shift+Home' 't C:\mkcad4\zeichnung\rocking7.t4g' 'k Return' 'w 3' 'm 700 450' 'k z' 'w 1' 'k 3' 'w 2' 'm 620 15' 'k space' 'w 2' 's reopened'
for f in '2 emf' '3 wmf'; do set -- $f
  bash $X 'k ctrl+e' 'w 1' "k $1" 'w 1' 'kd shift' 'k q' 'ku shift' 'w 2' 'k End' 'k shift+Home' "t C:\\mkcad4\\zeichnung\\rocking7.$2" 'k Return' 'w 3' "s ex_$2" 'k Return' 'w 3' 'k Escape'
done
bash $W/tools/stop.sh
