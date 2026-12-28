"""Cut the live capture, mix the narration, and write the review MP4."""
import argparse
import json
from pathlib import Path
import subprocess
import wave

FPS = 30
AUDIO_RATE = 22050
TABLE = Path(__file__).with_name("narration.tsv")
OUTPUT = Path("cut")
FULL = (800, 600, 0, 0)
BOARD = (800, 450, 0, 148)
PROMPT = (560, 316, 0, 284)


def ffmpeg(*args):
    subprocess.run(
        ["ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error",
         *map(str, args)], check=True,
    )


def narration(seconds):
    frames = bytearray(round(seconds * AUDIO_RATE) * 2)
    start = 0.0
    script = []
    for row in TABLE.read_text().splitlines():
        cue, duration, line = row.split("\t")
        minute, second = divmod(int(start), 60)
        script.append(f"[{minute:02}:{second:02}] {line}")
        offset = round((start + 0.28) * AUDIO_RATE) * 2
        with wave.open(str(Path("voice") / f"{cue}.wav")) as spoken:
            assert (spoken.getframerate(), spoken.getsampwidth(), spoken.getnchannels()) == (
                AUDIO_RATE, 2, 1,
            )
            samples = spoken.readframes(spoken.getnframes())
        assert offset + len(samples) <= round((start + float(duration)) * AUDIO_RATE) * 2
        frames[offset:offset + len(samples)] = samples
        start += float(duration)
    assert start == seconds
    (OUTPUT / "script.txt").write_text("\n\n".join(script) + "\n")
    with wave.open(str(OUTPUT / "narration.wav"), "wb") as mix:
        mix.setparams((1, 2, AUDIO_RATE, 0, "NONE", "not compressed"))
        mix.writeframes(frames)


def shot(number, source, source_start, duration, frame):
    width, height, x, y = frame
    viewport = (
        f"crop={width}:{height}:{x}:{y},"
        "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=lanczos,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1"
    )
    target = OUTPUT / f"shot-{number:03d}.mp4"
    ffmpeg(
        "-ss", f"{source_start:.3f}", "-i", source, "-an",
        "-filter_threads", 2, "-vf", viewport, "-frames:v", round(duration * FPS),
        "-c:v", "libx264", "-threads", 4, "-preset", "fast", "-crf", 16,
        "-pix_fmt", "yuv420p", "-r", FPS, target,
    )
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--use-existing-shots", action="store_true")
    parser.add_argument("--prefix", type=Path, help="First capture, if a pickup was recorded")
    args = parser.parse_args()
    OUTPUT.mkdir(exist_ok=True)
    timing = [(name, start, duration, Path("take.mkv")) for name, start, duration
              in json.loads(Path("timing.json").read_text())]
    if args.prefix:
        first_pickup = timing[0][0]
        prefix = []
        start = 0.5
        for row in TABLE.read_text().splitlines():
            name, seconds, _ = row.split("\t")
            if name == first_pickup:
                break
            prefix.append((name, start, float(seconds), args.prefix))
            start += float(seconds)
        timing = prefix + timing
    starts = {name: (start, source) for name, start, _, source in timing}
    total = sum(duration for _, _, duration, _ in timing)
    narration(total)
    # Each value is the time within the cue at which a new camera framing begins.
    cuts = {
        "intro": [(0, BOARD), (8, FULL)],
        "circle": [(0, FULL), (3.5, PROMPT)],
        "five": [(0, PROMPT)],
        "select": [(0, FULL), (5, PROMPT)],
        "reference": [(0, PROMPT)],
        "upper": [(0, BOARD)],
        "ends": [(0, FULL), (3, BOARD)],
        "labels": [(0, FULL), (2.5, BOARD)],
        "width": [(0, FULL), (7.8, (800, 450, 0, 83))],
        "pitch": [(0, (368, 282, 0, 235))],
        "height": [(0, FULL), (7.9, (360, 322, 0, 234))],
        "rows": [(0, (360, 322, 0, 234))],
        "finish": [(0, BOARD)],
    }
    shots = []
    for name, start, duration, source_path in timing:
        angles = cuts.get(name, [(0, FULL)])
        bounds = [offset for offset, _ in angles] + [duration]
        for index, (offset, frame) in enumerate(angles):
            if name == "intro" and index == 0:
                finish_start, source = starts["finish"]
                source_start = finish_start + 0.7
            else:
                source, source_start = source_path, start + offset
            length = bounds[index + 1] - offset
            if args.use_existing_shots:
                target = OUTPUT / f"shot-{len(shots):03d}.mp4"
            else:
                print(f"Cutting {name} at {source_start:.2f}s for {length:g}s", flush=True)
                target = shot(len(shots), source, source_start, length, frame)
            shots.append(f"file '{target.name}'\n")
    concat = OUTPUT / "shots.txt"
    concat.write_text("".join(shots))
    ffmpeg(
        "-f", "concat", "-safe", 1, "-i", concat, "-i", OUTPUT / "narration.wav",
        "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-af", "aformat=channel_layouts=stereo,loudnorm=I=-16.5:TP=-3.5:LRA=6",
        "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", OUTPUT / "cadintosh-classic.mp4",
    )


if __name__ == "__main__":
    main()
