"""Render the lines in the shooting script with the workshop's local speech tool."""
from pathlib import Path
import subprocess
import sys
import wave

root = Path(__file__).resolve().parent.parent
speak = Path(sys.argv[1])
scale = sys.argv[2] if len(sys.argv) > 2 else "1.18"
total = 0
for row in (root / "plan/script.txt").read_text().splitlines():
    if not row or row.startswith("#"):
        continue
    chapter, ident, line, extra = row.split("|")
    path = root / "voice" / f"{ident}.wav"
    with (root / "voice" / f"{ident}.log").open("w") as log:
        subprocess.run([speak, path, line, scale], stdout=log, stderr=log,
                       check=True, timeout=25)
    with wave.open(str(path)) as speech:
        duration = speech.getnframes() / speech.getframerate()
    total += duration + float(extra)
    print(ident, f"{duration:.2f}", flush=True)
print(f"{total:.2f} seconds of speech and scripted holds")
