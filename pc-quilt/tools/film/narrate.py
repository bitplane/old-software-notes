#!/usr/bin/env python3
"""Render each cue in the workshop voice and lay it on a common sample clock."""

import json
import subprocess
import sys
import wave
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "script.txt"
LEAD = 0.65
GAP = 0.55
TAIL = 2.5
# Extra time for the pointer to finish an action and the viewer to see its result.
HOLD = {"grid": 0.6, "stem": 0.7, "leaf": 0.5, "left_close": 0.5,
        "right_close": 0.7, "flip": 0.6, "size": 1.1, "green": 0.6}


def synthesize(speak, work):
    audio_dir = work / "voice"
    audio_dir.mkdir(parents=True, exist_ok=True)
    cues = {}
    with wave.open(str(work / "narration.wav"), "wb") as mix:
        for line in SCRIPT.read_text().splitlines():
            if " | " not in line:
                continue
            cue, words = line.split(" | ", 1)
            clip = audio_dir / f"{cue}.wav"
            subprocess.run([str(speak), str(clip), words, "1.05"], check=True)
            with wave.open(str(clip), "rb") as wav:
                rate = wav.getframerate()
                assert wav.getnchannels() == 1 and wav.getsampwidth() == 2
                if not cues:
                    mix.setparams(wav.getparams())
                    mix.writeframesraw(bytes(round(LEAD * rate) * 2))
                assert mix.getframerate() == rate
                start = mix.tell()
                frames = wav.getnframes()
                mix.writeframesraw(wav.readframes(frames))
                gap = TAIL if cue == "end" else GAP + HOLD.get(cue, 0)
                mix.writeframesraw(bytes(round(gap * rate) * 2))
                cues[cue] = {"start": start / rate, "speech": frames / rate}
        duration = mix.tell() / mix.getframerate()
    (work / "timing.json").write_text(json.dumps(
        {"cues": cues, "duration": duration}, indent=2) + "\n")
    for cue, timing in cues.items():
        print(f"{cue:12} {timing['start']:7.2f}  +{timing['speech']:5.2f}")
    print(f"Total {duration:.2f} seconds")


if __name__ == "__main__":
    synthesize(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
