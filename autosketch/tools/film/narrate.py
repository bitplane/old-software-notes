"""Render the cue script with the workshop voice and report the clip lengths."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from subprocess import run
import wave

HERE = Path(__file__).resolve().parent


def clips(directory):
    return dict(line.split("\t", 1) for line in
                (directory / "narration.tsv").read_text().splitlines() if line.strip())


def duration(path):
    with wave.open(str(path), "rb") as wav:
        return wav.getnframes() / wav.getframerate()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("speak", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    def synthesize(cue):
        name, line = cue
        path = args.output / f"{name}.wav"
        run([str(args.speak.resolve()), str(path), line, "1.07"], check=True,
            capture_output=True)
        return name, duration(path)

    with ThreadPoolExecutor(3) as pool:
        for name, length in pool.map(synthesize, clips(HERE).items()):
            print(f"{name} {length:.2f}", flush=True)


if __name__ == "__main__":
    main()
