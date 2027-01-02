import os,subprocess
MAIN={'draw':55,'change':71,'text':87,'dim':103,'file':119,'assist':135,'surf':199,'siding':231,'style':263,'sym':327}
BACK=343
def save(n,dwg=True):
    a=['menu:119','menu:39','s:1','kc:'+n,'k:Return','s:2','menu:135','s:1.5','kc:'+n,'k:Return','s:3']
    if dwg: a+=['menu:151','s:1.5','kc:'+n,'k:Return','s:3']
    return a
# quit to DOS and start the program again: empty drawing, last point 0,0 (we are on the FILE menu)
restart=['menu:295','s:1','kc:n','s:0.5','kc:q','s:2','kc:landscap','k:Return','s:4']
def run(a,T=580): subprocess.run(['./run.sh','x']+a,env=dict(os.environ,T=str(T)),stdout=subprocess.DEVNULL)
class D:
    def __init__(s): s.a=[];s.L=(0,0)
    def __call__(s,*acts): s.a+=acts;return s
    def menu(s,*rows):
        s.a+=['menu:%d'%r for r in rows];s.a+=['at:200,300'];return s
    def main(s,name,*rows): return s.menu(MAIN[name],*rows)
    def back(s,n=1): s.a+=['menu:343']*n;return s
    def p(s,x,y):
        f=lambda v:('%.4f'%v).rstrip('0').rstrip('.')
        s.a+=['t:%s,%s'%(f(x-s.L[0]),f(y-s.L[1]))];s.L=(x,y);return s
    def pick(s,x,y):  # a point that a macro takes with CR,=,@ : the last point stays where it was
        L=s.L; s.p(x,y); s.L=L; return s
    def esc(s): s.a+=['k:Escape','s:0.5'];return s
