"""raw/take.pkl -> raw/cut.pkl: open on the finished drawing while he states the job, and keep the camera drifting where
nothing else moves."""
import os,pickle
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=pickle.load(open(W+'/raw/take.pkl','rb'))
start={n:i for i,n in d['lines']}; S=lambda t:int(t*30)
intro=start['intro']-9
d['seq'][:intro]=[d['seq'][-1]]*intro
cams=[c for c in d['cams'] if c[0]>=start['drives']]
cams+=[(0,160,100,1.0,0),(S(.9),160,105,1.12,2.0),(S(3.0),160,72,2.1,1.4),(S(4.7),82,128,2.2,1.3),(S(6.3),240,128,2.2,1.6),(S(8.0),160,100,1.0,.9),
       (intro,160,100,1.0,0),(start['intro'],125,56,1.55,3.0),(start['intro']+S(4.5),125,60,1.75,5.5),
       (start['erase']+S(3.2),160,66,2.55,5.0),(start['mirror']+S(.7),92,130,3.3,4.5),(start['end']+S(2.4),160,97,1.1,5.0)]
cams+=[(start['outline']+S(3.2),80,135,1.7,3.5),(start['ground']+S(6.2),160,130,1.45,4.5),(start['hot']+S(3.4),80,140,2.9,4.0),
       (start['lower']+S(8.4),160,135,1.8,2.5),(start['filament']+S(.2),136,88,1.6,1.5),(start['filament']+S(2.5),132,100,2.0,7.0)]
d['cams']=sorted(cams,key=lambda e:e[0])
pickle.dump(d,open(W+'/raw/cut.pkl','wb'))
print(len(d['seq'])/30,'s')
