import json,glob
import os; W=os.environ['W']; ev=json.load(open(W+'/take/events.raw.json'))
def idx(n): return [k for k,e in enumerate(ev) if e['t']=='cue' and e['name']==n][0]
scr=[e for e in ev if e['t']=='screen']; fin=dict(scr[-1]); first=dict(scr[0]); i=idx('new1')
ev=[{'t':'cue','name':'open1'},fin,{'t':'cue','name':'open2'},{'t':'cue','name':'open3'}]+ev[:i+1]+[first]+ev[i+1:]
json.dump(ev,open(W+'/take/events.json','w'),indent=0)
print('final img',fin['img'])
