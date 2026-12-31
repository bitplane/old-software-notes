from sk import *
import read_skd, struct
subprocess.run(['bash',W+'/tools/boot2.sh']); time.sleep(3); shot('boot')
os.makedirs(W+'/pics',exist_ok=True)
names=sorted(os.path.basename(f)[:-4] for f in glob.glob(WK+'/SKD/*,de9'))
if len(sys.argv)>1: names=sys.argv[1:]
print(len(names))
def content(f):
    b=[e['bbox'] for e in read_skd.read(f)['entities'] if e['name']!='group-end']
    if not b: return None
    return min(x[0] for x in b),min(x[1] for x in b),max(x[2] for x in b),max(x[3] for x in b)
def tryplot(n):
    m('file',14,1.2); named(n); time.sleep(.8); click(232,307,1)
    return waitfile('PLT',n,20)
for n in names:
    f=fileat('SKD',n); b=content(f); z=0
    opn(n,1.2)
    if n=='many300': time.sleep(8)
    if b and (b[0]<0 or b[1]<0 or b[2]>12 or b[3]>8.9 or max(b[2]-b[0],b[3]-b[1])<.1 and n!='l_zero' and not n.startswith('pt')): full(); z=1
    if n.startswith('pt_neg'): full(); z=1
    time.sleep(.4); acorn.shot('Z_'+n)
    t=time.time(); slide(n); s=waitfile('SLD',n,5); p=None
    if not s: shot('noslide_'+n); key('Escape'); click(320,245,.5)
    if b:
        p=tryplot(n)
        if not p: shot('noplot_'+n); key('Escape'); click(320,245,.5); key('Escape')
        elif n=='many300': time.sleep(10)
        else: time.sleep(.5)
    print(n,'zoomed' if z else '', bool(s), bool(p), flush=True)
print('DONE')
