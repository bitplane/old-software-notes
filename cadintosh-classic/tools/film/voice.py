"""Synthesize the timed narration with the workshop voice."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import wave

TABLE = Path(__file__).with_name("narration.tsv")
VOICE = Path(sys.argv[1])
OUT = Path("voice")
OUT.mkdir(exist_ok=True)


def synthesize(row):
    cue, length, line = row.split("\t")
    audio = OUT / f"{cue}.wav"
    spoken = line.replace("CADintosh", "Cadintosh")
    if not audio.is_file() or audio.stat().st_size <= 44:
        subprocess.run([VOICE, audio, spoken], check=True, capture_output=True, text=True)
    with wave.open(str(audio)) as wav:
        seconds = wav.getnframes() / wav.getframerate()
    print(f"{cue:11} {seconds:5.2f} / {length}s")
    if seconds + 0.55 > int(length):
        raise ValueError(f"Narration exceeds cue {cue}")


with ThreadPoolExecutor(max_workers=2) as pool:
    list(pool.map(synthesize, TABLE.read_text().splitlines()))
