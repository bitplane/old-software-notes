#!/usr/bin/env python3
"""Assemble the narration and make the full-HD master."""
import json
from pathlib import Path
import subprocess
import sys
import wave

work = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
markers = json.loads((work / "markers.json").read_text())
duration = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration",
     "-of", "default=nw=1:nk=1", work / "live.mkv"], text=True
))
with wave.open(str(work / "narration.wav"), "wb") as mix:
    rate = 22050
    mix.setparams((1, 2, rate, 0, "NONE", "not compressed"))
    samples = 0
    for name, delay in markers.items():
        with wave.open(str(work / "voice" / (name + ".wav"))) as voice:
            assert (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) == (1, 2, rate)
            silence = round(rate * delay) - samples
            if silence < 0:
                raise ValueError(f"Overlapping narration at {name}")
            mix.writeframes(b"\0\0" * silence)
            mix.writeframes(voice.readframes(voice.getnframes()))
            samples += silence + voice.getnframes()
    mix.writeframes(b"\0\0" * max(0, round(rate * duration) - samples))

subprocess.run(
    ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning", "-y",
     "-i", work / "live.mkv", "-i", work / "narration.wav",
     "-vf", "fps=30,scale=1728:1080:flags=neighbor,pad=1920:1080:96:0:0x202020,setsar=1",
     "-af", "aformat=sample_fmts=fltp,highpass=f=65,loudnorm=I=-17:LRA=7:TP=-1.5",
     "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-threads", "6",
     "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-ar", "48000", "-b:a", "128k", "-movflags", "+faststart",
     "-shortest", output],
    check=True,
)
