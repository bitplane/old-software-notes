#!/usr/bin/env python3
"""revoice.py OLDVOICE NEWVOICE CUT.mp4 TIMELINE.tsv OUT.mp4 : lay re-spoken lines on a finished cut, picture untouched.
Each line starts where edit.py put it; one that is now too long for its place is sped up a little."""
import json, os, re, subprocess, sys, wave
old, new, cut, tl, out = sys.argv[1:6]
def dur(f):
    with wave.open(f) as w: return w.getnframes()/w.getframerate()
marks = []
for row in open(tl):
    name, a, b = row.split("\t")[:3]; a, b = float(a), float(b)
    names = [name] + ([name+"_2"] if os.path.exists(f"{old}/{name}_2.wav") else [])
    d = [dur(f"{old}/{n}.wav") for n in names]; at = a + .3
    for i, n in enumerate(names):
        marks.append((n, at))
        if i+1 < len(names): at += d[i] + max(.5, min(4.5, (b-a) - sum(d) - .9))
total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cut]))
with wave.open(f"{new}/{marks[0][0]}.wav") as w: ch, sw, rate = w.getnchannels(), w.getsampwidth(), w.getframerate()
tmp = out + ".voice.wav"
with wave.open(tmp, "wb") as m:
    m.setnchannels(ch); m.setsampwidth(sw); m.setframerate(rate); at = 0
    for i, (n, t) in enumerate(marks):
        f = f"{new}/{n}.wav"; room = (marks[i+1][1] if i+1 < len(marks) else total) - t - .15
        if dur(f) > room:
            k = dur(f)/room; print(f"{n}: sped up {k:.2f}")
            subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", f, "-af", f"atempo={k:.3f}", out+".part.wav"], check=True); f = out+".part.wav"
        s = max(at, round(t*rate))
        with wave.open(f) as w: c = w.getnframes(); m.writeframes(bytes((s-at)*ch*sw)); m.writeframes(w.readframes(c))
        if at and (s-at)/rate > 4.5: print(f"quiet {(s-at)/rate:.1f} s before {n}")
        at = s+c
    m.writeframes(bytes(max(0, round(total*rate)-at)*ch*sw))
chain = "aresample=48000,pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3:LRA=7"
r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", tmp, "-af", chain+":print_format=json", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
chain += f":measured_I={j['input_i']}:measured_LRA={j['input_lra']}:measured_TP={j['input_tp']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", cut, "-i", tmp, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", chain,
    "-c:a", "aac", "-ar", "48000", "-b:a", "160k", "-t", f"{total:.3f}", "-map_metadata", "-1", "-movflags", "+faststart", out], check=True)
