import json,subprocess,sys
import os; W=os.environ.get('W', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
p=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',W+'/takes/main.avi','-vf','select=between(n\\,11000\\,13500)*not(mod(n\\,10)),crop=170:12:234:188','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
n=170*12; l=[sum(p[i:i+n])for i in range(0,len(p)-n+1,n)]
e=l[-1]; k=next(i for i in range(len(l)) if all(x==e for x in l[i:]))
f=11000+10*k; print('finished at',f,(f-9470)/71.47)
d=json.load(open(W+'/takes/main.json')); c=d['cues']
c['05a']=[9499,10070,6.71]; c['05b']=[10070,10975,11.03]; c['05c']=[10975,f+25,7.45]
json.dump(d,open(W+'/takes/main.json','w'),indent=0); print(c['05c'])
