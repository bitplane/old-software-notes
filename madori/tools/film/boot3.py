import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from x import *
# try several ways of starting until the part selector comes up; usage: boot3.py TRIES PIN...
pins=sys.argv[2:] or ['']
for k in range(int(sys.argv[1])):
    pin=pins[k%len(pins)]
    env={**os.environ,'DBG':'err+all,fixme-all','PIN':pin if pin!='-' else ''}
    subprocess.run(['bash',W+'/scripts/restart.sh','14'],timeout=120,env=env)
    mv(216,61); c(216,61,s=7)
    t=open(W+'/wine.log',errors='replace').read(); ok=vis(); print(k,pin,'vis',ok,'nested',t.count('nested'),time.strftime('%T'),flush=True)
    if ok: break
