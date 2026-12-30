# frames.py CUE T1,T2,... : stills from the recording at seconds within a cue, as one sheet edit/f.png
import json,subprocess,sys
import os; W=os.environ.get('W', os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D=json.load(open(W+'/takes/main.json'))['cues']; fs=[]
for a in sys.argv[1:]:
    c,ts=a.split(':'); fs+=[int(D[c][0]+float(t)*71.47) for t in ts.split(',')]
subprocess.run(['ffmpeg','-v','error','-y','-threads','2','-i',W+'/takes/main.avi','-vf','select='+'+'.join('eq(n\\,%d)'%f for f in fs)+',tile=3x%d:padding=6:color=red'%(-(-len(fs)//3)),'-frames:v','1','-update','1',W+'/edit/f.png'],check=True)
