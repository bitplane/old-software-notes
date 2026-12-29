"""joins cut/*.mp4 and lays each voice line where its picture starts; loudness like the other films (-16.4 LUFS)"""
import json,wave,subprocess,struct,numpy as np
ORDER='a1 a2 b c d e1 e2 e3 f g h1 h2'.split(); R=48000; off=0; tr=[]; mk=[]
open('cut/list.txt','w').write(''.join("file '%s.mp4'\n"%n for n in ORDER))
for n in ORDER:
    k=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0','cut/%s.mp4'%n]).decode().strip().strip(','))
    for f,t,v in json.load(open('cut/%s.json'%n)):
        if t=='say':
            a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','voice/%s.wav'%v,'-f','s16le','-ac','1','-ar',str(R),'-']),np.int16); tr.append(((off+f)/30+.25,a)); mk.append((round((off+f)/30,1),v))
    off+=k
out=np.zeros(int(off/30*R),float)
for t,a in tr: i=int(t*R); a=a[:len(out)-i]; out[i:i+len(a)]+=a
w=wave.open('cut/voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes()); w.close()
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','cut/voice.wav','-af','ebur128','-f','null','-'],stderr=subprocess.PIPE).stderr.decode(); I=float(e.split('I:')[-1].split()[0]); g=-16.4-I
subprocess.check_call(['ffmpeg','-v','error','-y','-f','concat','-i','cut/list.txt','-i','cut/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=%.2fdB,alimiter=limit=0.89:level=false,aformat=channel_layouts=stereo'%g,'-c:a','aac','-b:a','160k','-map_metadata','-1','-movflags','+faststart','cad-m-c64.mp4'])
print(off/30,'s; gain',g); print(mk)
