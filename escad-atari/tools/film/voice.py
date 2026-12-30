"""voice.py [ID...] - speaks the lines of tools/script.txt into voice/ID.wav; prints lengths and sounds.
SAY respells the German for the narrator's voice; the script keeps the real words."""
import sys, wave, pathlib, os, re
V = pathlib.Path('~/oldcad-data/shared/voice'); sys.path.insert(0, str(V/'voicelib/python3.14/site-packages'))
from piper import PiperVoice, SynthesisConfig
W = pathlib.Path(__file__).resolve().parent.parent
SAY = {'Alles klar': '[[ˈɑləs klˈɑːɹ]]', 'Befehl eingeben': '[[bəfˈeɪl ˈaɪnɡˌeɪbən]]', 'Kreis': '[[kɹˈaɪs]]', 'Durchmesser': '[[dˈʊɹkmˌɛsɚ]]',
       'Gepickt': '[[ɡəpˈɪkt]]', 'Linie': '[[lˈiːniə]]', 'Bemassung': '[[bəmˈɑːsʊŋ]]', 'Hor ': '[[hˈɔːɹ]] ', 'Ver ': '[[vˈɛɹ]] ', 'Set Größe': '[[sˈɛt ɡɹˈuːsə]]',
       'Speichern': '[[ʃpˈaɪkɚn]]', 'Nein': '[[nˈaɪn]]', 'Ja': '[[jˈɑː]]', 'Genau': '[[ɡənˈaʊ]]', 'Laden': '[[lˈɑːdən]]', 'Datei-Ende': '[[dɑːtˈaɪ ˈɛndə]]',
       'Anfahrbedingungen': '[[ˈɑnfɑːɹ bədˌɪŋʊŋən]]', 'S T': '[[ˈɛs tˈiː]]', 'ESS-cad': 'E S cad', 'A P T': '[[ˈeɪ pˈiː tˈiː]]', 'Daten': '[[dˈɑːtən]]'}
v = PiperVoice.load(str(V/'engine/narrator.onnx')); tot = 0
for l in open(W/'tools/script.txt'):
    if '|' not in l: continue
    i, t = [x.strip() for x in l.split('|', 1)]
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    for a, b in SAY.items(): t = t.replace(a, b)
    t = re.sub(r'\]\] is ', ' ɪz]] ', t)
    t = re.sub(r'\]\]([.,?!]? ?)', lambda m: m[1] + ']]', t)        # the engine drops what follows a bracket
    o = str(W/'voice'/(i + '.wav'))
    with wave.open(o, 'wb') as w: v.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=1.0))
    with wave.open(o) as w: n = w.getnframes()/w.getframerate()
    tot += n; print(i, '%.2f' % n, ' | '.join(''.join(p) for p in v.phonemize(t)))
print('total %.1f' % tot)
