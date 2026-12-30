#!/usr/bin/env python3
"""Speak the tutorial and write the scene timing used by the drawing take."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import wave

FILM = Path(__file__).resolve().parents[1]
SPEAK = FILM.parents[3] / "shared/voice/speak"
RATE = 22050

# Small margins let the pointer reach its first control and the last result settle.
TAIL = {"intro": 1.2, "dim_room": 4.0, "save": 5.0}


def voice_line(line, working):
    scene, words = line.split("\t", 1)
    target = working / f"{scene}.wav"
    subprocess.run([SPEAK, target, words, "1.12"], check=True, capture_output=True)
    with wave.open(str(target)) as source:
        assert source.getframerate() == RATE
        assert source.getsampwidth() == 2
        assert source.getnchannels() == 1
        return scene, source.readframes(source.getnframes())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    working = args.work / "voice"
    working.mkdir(parents=True, exist_ok=True)
    lines = (FILM / "plan/script.tsv").read_text().splitlines()

    with ThreadPoolExecutor(max_workers=3) as pool:
        voices = list(pool.map(lambda line: voice_line(line, working), lines))

    rows = []
    start = 0
    with wave.open(str(args.work / "narration.wav"), "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for scene, samples in voices:
            head = .65
            duration = (len(samples) // 2) / RATE + head + TAIL.get(scene, 1.0)
            frames = round(duration * 30)
            assert RATE % 30 == 0
            out.writeframes(b"\0\0" * round(head * RATE))
            out.writeframes(samples)
            remaining = frames * (RATE // 30) - len(samples) // 2 - round(head * RATE)
            out.writeframes(b"\0\0" * remaining)
            rows.append(f"{scene}\t{start}\t{frames}\n")
            start += frames
    (args.work / "timing.tsv").write_text("".join(rows))
    print(f"{start / 30:.2f} seconds")


if __name__ == "__main__":
    main()
