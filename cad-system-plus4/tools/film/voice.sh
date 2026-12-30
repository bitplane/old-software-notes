cd "$(dirname "$0")"; grep -v '^#' script.txt | while IFS='|' read -r i t g; do ~/oldcad-data/shared/voice/speak voice/$i.wav "$t" </dev/null >voice/$i.log 2>&1 || echo FAIL $i; done
python3 - <<'P'
import wave
L=[l.split('|') for l in open('script.txt') if l[0]!='#']; T=0
for i,t,g in L:
    w=wave.open('voice/%s.wav'%i); d=w.getnframes()/w.getframerate(); T+=d+float(g); print(i,round(d,1),end='; ')
print('\ntotal',round(T,1))
P
