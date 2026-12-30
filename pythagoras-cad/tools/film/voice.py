import subprocess as sp,wave,json,sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).parent)); sys.dont_write_bytecode=True
from script import BEATS,PRELUDE,CODA
W=Path(__file__).resolve().parent.parent/'voice'
lines={b[0]:b[1] for b in BEATS}; lines.update({f'pre{i}':s for i,s in enumerate(PRELUDE)}); lines['coda']=CODA
def one(it):
    n,s=it; p=W/f'{n}.wav'; c=W/f'{n}.txt'
    if not p.exists() or not c.exists() or c.read_text()!=s:
        sp.run(['~/oldcad-data/shared/voice/speak',str(p),s],check=True,capture_output=True,timeout=120); c.write_text(s)
    with wave.open(str(p)) as v: return n,v.getnframes()/v.getframerate()
with ThreadPoolExecutor(3) as ex: dur=dict(ex.map(one,lines.items()))
(W/'dur.json').write_text(json.dumps(dur)); print('total',round(sum(dur.values())),len(dur))
