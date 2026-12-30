# The opening: the finished drawing (last picture of e1), slow camera moves over it.
import pickle,zlib,os
W=os.path.expanduser('~/work/home-plan-dos')
fr,ev=pickle.load(open(W+'/take/e1.pkl','rb')); last=fr[-1]
def sc(n,*cams):
    e=[['cue',n],['f',0,1]]; t=0
    for at,x,y,w,d in cams:
        e+=[['f',0,round(at*30)-t] ] if round(at*30)>t else []
        t=max(t,round(at*30)); e.append(['cam',x,y,w,d])
    pickle.dump(([last],e),open(f'{W}/take/{n}.pkl','wb'))
# o1: the whole of her, then in on the house
sc('o1',(0,0,160,520,0),(3.4,40,165,400,4.5))
# o2: along the walkway on one side, then down to the other
sc('o2',(0,0,108,320,1.6),(1.8,140,108,320,3.2),(5.0,140,268,320,1.6),(6.6,0,268,320,3.4))
# o3: back to the whole of her
sc('o3',(0,0,128,480,2.5),(3.0,0,160,520,5.0))
