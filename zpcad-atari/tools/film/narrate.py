#!/usr/bin/env python3
"""Read the film script and render individual narrator cues in the work folder."""
import json
from pathlib import Path
import subprocess
import sys
import wave

film = Path(__file__).resolve().parents[1]
shop = film.parents[3]
work = Path(sys.argv[1])
voices = work / "voice"
voices.mkdir(parents=True, exist_ok=True)
scenes = json.loads((film / "plan/script.json").read_text())
for scene in scenes:
    path = voices / (scene["id"] + ".wav")
    subprocess.run(
        [shop / "shared/voice/speak", path, scene["voice"], "1.04"],
        check=True,
    )
    with wave.open(str(path)) as take:
        scene["duration"] = take.getnframes() / take.getframerate()

(work / "scenes.json").write_text(json.dumps(scenes, indent=2) + "\n")
