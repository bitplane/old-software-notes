#!/usr/bin/env python3
"""narrate.py WAVDIR [CUE...] - speaks plan/script.txt, one wav for each cue, with the German words said the German way."""
import pathlib,re,sys,wave
V=pathlib.Path('~/oldcad-data/shared/voice'); sys.path.insert(0,str(V/'voicelib/python3.14/site-packages'))
from piper_tts import PiperVoice,SynthesisConfig
SAY={'Vogelperspektive':'fˈoːɡəlpɛɹspɛktˌiːvə','Perspektive':'pˌɛɹspɛktˈiːvə','Datei':'dɑːtˈaɪ','Zuladen':'tsˈuːlɑːdən','Laden':'lˈɑːdən','Mach hin':'mˈɑːx hˈɪn',
 'Transformationen':'tɹˌɑːnsfɔːɹmɑːtsɪˈoːnən','Verschiebung':'fɛɹʃˈiːbʊŋ',"Let's Fetz":'lˈɛts fˈɛts','Sichern':'zˈɪçɚn','Sicht':'zˈɪçt','Standort':'ʃtˈɑːndɔːɹt','Banane':'bɑːnˈɑːnə','Parameter':'pɚˈæmɪɾɚ'}
o=pathlib.Path(sys.argv[1]); o.mkdir(exist_ok=True); v=PiperVoice.load(str(V/'engine/narrator.onnx')); tot=0
for l in (pathlib.Path(__file__).parents[1]/'plan/script.txt').read_text().splitlines():
    if ' | ' not in l: continue
    c,t=l.split(' | ',1)
    if len(sys.argv)>2 and c not in sys.argv[2:]: continue
    t=re.sub('('+'|'.join(sorted(map(re.escape,SAY),key=len,reverse=True))+r')(\.?)',lambda m:'[['+SAY[m[1]]+m[2]+(' ' if m[2] else '')+']]',t)
    with wave.open(str(o/f'{c}.wav'),'wb') as w: v.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1.08))
    with wave.open(str(o/f'{c}.wav')) as w: n=w.getnframes()/w.getframerate()
    tot+=n; print(c,round(n,2),''.join(''.join(p) for p in v.phonemize(t))[:150])
print('total',tot)
