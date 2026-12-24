#!/bin/bash
# say.sh [ID...] - speak the script (or these lines) on the other computer, fetch the sound, print the total
cd ~/tmp/surfcam-film; scp -q plan/script.txt brett:tmp/surfcam-film/plan/ 2>/dev/null; scp -q film/*.py brett:tmp/surfcam-film/film/ 2>/dev/null
ssh brett "cd ~/tmp/surfcam-film; mkdir -p voice; export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=\$HOME/tmp/xcad-film/voicelib; [ -d \$PYTHONPATH/python3.14 ] && PYTHONPATH=\$(ls -d \$PYTHONPATH/python3*/site-packages); nice python3 film/sayall.py $* 2>/dev/null" 2>/dev/null
scp -q 'brett:tmp/surfcam-film/voice/*' voice/ 2>/dev/null; python3 -c "
import json; s=json.load(open('voice/sent.json')); print(len(s),'lines,',round(sum(v[-1] for v in s.values()),1),'seconds')"
