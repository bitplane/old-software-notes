# from the work folder, on the host: speak every line of script.txt into voice/ID.wav (ids given: only those)
while IFS='|' read -r i t; do case " ${*:-$i} " in *" $i "*) ${SHOP:?the workshop folder}/shared/voice/speak voice/$i.wav "$t" </dev/null >voice/$i.log 2>&1 || echo FAIL $i;; esac; done < script.txt
python3 -I -c "
import wave,glob,os
T=0
for l in open('script.txt'):
    i=l.split('|')[0]; w=wave.open('voice/%s.wav'%i); d=w.getnframes()/w.getframerate(); T+=d; print(i,round(d,1),end='; ')
print('total',round(T,1))"
