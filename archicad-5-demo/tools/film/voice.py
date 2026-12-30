import os,sys,subprocess as sp,wave,json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from script import BEATS,PRELUDE,CODA,EXTRA
W=Path(__file__).resolve().parent.parent/'voice'
lines={b[0]:b[1] for b in BEATS}
lines.update({f'pre{i}':t for i,t in enumerate(PRELUDE)}); lines['coda']=CODA
lines.update({f'x_{k}':v for k,v in EXTRA.items()})
def one(it):
    n,t=it; p=W/f'{n}.wav'; c=W/f'{n}.txt'
    if not p.exists() or not c.exists() or c.read_text()!=t:
        sp.run([os.environ['SHOP']+'/shared/voice/speak',str(p),t],check=True,capture_output=True); c.write_text(t)
    with wave.open(str(p)) as v: return n,v.getnframes()/v.getframerate()
with ThreadPoolExecutor(2) as ex: dur=dict(ex.map(one,lines.items()))
(W/'dur.json').write_text(json.dumps(dur)); print('total',sum(dur.values()))
