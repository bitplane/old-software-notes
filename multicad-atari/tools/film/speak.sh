# on the host: speak.sh  -> v/ID.wav for each line of script.txt
cd ~/work/multicad-atari
while IFS='|' read -r a t; do [ -f v/$a.txt ] && [ "$(cat v/$a.txt)" = "$t" ] && continue
  timeout 200 ${WS:?the workshop folder}/shared/voice/speak v/$a.wav "$t" 1.15 >>v/log 2>&1 && printf %s "$t" > v/$a.txt; done < script.txt
