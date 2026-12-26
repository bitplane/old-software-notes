"""pick.py ID... - the recogniser on this machine writes down every take; keeps the results in work/heard.json (file: {lang: text})"""
import subprocess,json,glob,os,sys
J='work/heard.json'; H=json.load(open(J)) if os.path.exists(J) else {}
G=()
for f in sorted(glob.glob('takes/*.wav')):
    k=os.path.basename(f)[:-4]; i=k.split('.')[0]
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    for l in (('en','de') if i in G else ('en',)):
        if l in H.get(k,{}): continue
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af','adelay=350,apad=pad_dur=0.35','-ac','1','-ar','16000','work/p.wav'],check=True)
        r=subprocess.run(['curl','-s','-m','60','--form-string','response_format=json','--form-string','language='+l,'-F','file=@work/p.wav','http://127.0.0.1:8000/v1/audio/transcriptions'],capture_output=True).stdout
        H.setdefault(k,{})[l]=json.loads(r)['text'].strip().replace('\n',' ')
    json.dump(H,open(J,'w'),ensure_ascii=False,indent=0)
