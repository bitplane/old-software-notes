"""Render the cue script with the workshop voice."""
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess

WORKSHOP = Path(os.environ.get("OLDCAD_DATA", "/data/gaz/tmp/oldcad-data"))


def script():
    for paragraph in Path("script.txt").read_text().strip().split("\n\n"):
        cue, *lines = paragraph.splitlines()
        yield cue, lines


def episodes():
    for cue, lines in script():
        for index, line in enumerate(lines, 1):
            yield cue, index, line


def speak(episode):
    cue, index, line = episode
    wav = Path("voice") / f"{cue}-{index}.wav"
    if not wav.exists() or wav.stat().st_mtime < Path("script.txt").stat().st_mtime:
        result = subprocess.run([WORKSHOP / "shared/voice/speak", wav, line, "1.04"],
                                check=True, text=True, capture_output=True)
        print(wav, result.stdout.split("s ", 1)[0] + "s", flush=True)


if __name__ == "__main__":
    Path("voice").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=3) as executor:
        list(executor.map(speak, episodes()))
