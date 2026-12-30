# voices.py SCRIPT DIR: one wav per cue, through the same engine as shared/voice/speak; skips lines that did not change
import sys, wave, pathlib, warnings; warnings.filterwarnings("ignore")
import os; H = pathlib.Path(os.environ["SHOP"]) / "shared/voice"; sys.path.insert(0, str(H / "voicelib/python3.14/site-packages"))
from piper import PiperVoice, SynthesisConfig
v = None; d = pathlib.Path(sys.argv[2]); d.mkdir(exist_ok=True); tot = 0
for l in open(sys.argv[1]):
    if " | " not in l: continue
    c, t = l.strip().split(" | ", 1); w = d / f"{c}.wav"; k = d / f"{c}.txt"
    if not (w.exists() and k.exists() and k.read_text() == t):
        v = v or PiperVoice.load(str(H / "engine/narrator.onnx"))
        with wave.open(str(w), "wb") as f: v.synthesize_wav(t, f, syn_config=SynthesisConfig(length_scale=1.0))
        k.write_text(t)
        print(c, "|".join("".join(p) for p in v.phonemize(t)))
    with wave.open(str(w)) as f: n = f.getnframes() / f.getframerate()
    tot += n; print(c, f"{n:.2f}")
print("total", round(tot, 1))
