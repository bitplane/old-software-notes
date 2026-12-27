#!/usr/bin/env python3
"""Build timed narration with the workshop's existing voice."""
import concurrent.futures
import json
import os
from pathlib import Path
import subprocess
import wave

work = Path(os.environ.get("MT_WORK", Path.cwd()))
speak = Path(os.environ["MT_SPEAK"])
here = Path(__file__).parent
cues = json.loads((here / "cues.json").read_text())
beats = json.loads((here / "narration-beats.json").read_text())
sound = work / "sound"
sound.mkdir(exist_ok=True)
rate = 22050

def line(cue):
    name, _, offset, _, _, words = cue
    entries = beats.get(name, [[offset, words]])
    chunks = bytearray()
    for number, (at, text) in enumerate(entries):
        target = sound / f"{name}-{number}.wav"
        subprocess.run([str(speak), str(target), text, "0.97"], capture_output=True, check=True)
        with wave.open(str(target)) as clip:
            assert (clip.getframerate(), clip.getnchannels(), clip.getsampwidth()) == (rate, 1, 2)
            start = round(at * rate)
            gap = start - len(chunks) // 2
            if gap < 0:
                raise ValueError(f"{name} beat {number + 1} overlaps the previous line")
            chunks.extend(b"\0\0" * gap)
            chunks.extend(clip.readframes(clip.getnframes()))
    with wave.open(str(sound / f"{name}.wav"), "wb") as output:
        output.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        output.writeframes(chunks)
    return name, round(len(chunks) / 2 / rate, 3)

with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    for name, duration in pool.map(line, cues):
        print(name, duration, flush=True)
