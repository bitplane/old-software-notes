cd ~/work/master-cad; mkdir -p v2
while IFS='|' read -r a b; do a=${a// /}; t="${b# }"; [ -f v2/$a.txt ] && [ "$(cat v2/$a.txt)" = "$t" ] && continue
 ${WS}/shared/voice/speak v2/$a.wav "$t" 1.15 >> v2/log 2>/dev/null && printf %s "$t" > v2/$a.txt; done < script.txt
