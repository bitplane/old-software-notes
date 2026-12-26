"""Keep the recorded bCAD actions at hand speed and add holds for speech."""
from contextlib import contextmanager
import json
from pathlib import Path
import subprocess
import wave
import array

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
RATE = 22050
FPS = 30
SIZE = (640, 480)
FRAME_BYTES = SIZE[0] * SIZE[1] * 3
CARD_SECONDS = 3.5
# bCAD rapidly redraws coordinate prompts during these dimensions.
SAMPLE_DIMENSIONS = {"f3", "f4", "f5", "f51", "f6"}

@contextmanager
def video(command, **options):
    process = subprocess.Popen(command, **options)
    try:
        yield process
        if process.stdin:
            process.stdin.close()
        if process.stdout:
            process.stdout.close()
        status = process.wait(timeout=12)
        if status:
            raise RuntimeError(f"ffmpeg exited with {status}")
    finally:
        if process.poll() is None:
            process.kill()
            process.wait(timeout=4)

def make_edit():
    raw = ROOT / "raw"
    take = json.loads((raw / "record.json").read_text())
    picture = Image.open(ROOT / "shots/picture.png").convert("RGB").tobytes()
    cursor = 0
    timeline = []
    base = ["ffmpeg", "-hide_banner", "-loglevel", "error"]
    decode = base + ["-threads", "2", "-i", str(raw / "drawing.mkv"),
                     "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]
    encode = base + [
        "-y", "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", "640x480",
        "-framerate", "30", "-i", "-", "-an", "-c:v", "libx264rgb", "-crf", "0",
        "-preset", "ultrafast", "-threads", "2", str(raw / "screen.mkv"),
    ]
    with video(decode, stdout=subprocess.PIPE) as src, video(encode, stdin=subprocess.PIPE) as dest:
        source_frame = 0
        saved_at = None
        held = None
        for item in take:
            start = cursor / FPS
            lead = round((item["audio"] + item["lead"]) * FPS)
            spoken = round((item["audio"] + item["voice"] + item["extra"]) * FPS)
            frames = round(item["length"] * FPS)
            if "source" in item:
                target = round(item["source"] * FPS)
                while source_frame < target:
                    if len(src.stdout.read(FRAME_BYTES)) != FRAME_BYTES:
                        raise EOFError(f'screen recording ended before {item["id"]}')
                    source_frame += 1
                current = src.stdout.read(FRAME_BYTES)
                if len(current) != FRAME_BYTES:
                    raise EOFError(f'screen recording ended at {item["id"]}')
                source_frame += 1
                if held is None:
                    held = current
                for _ in range(lead):
                    dest.stdin.write(held)
                sample = current
                for i in range(frames):
                    if i:
                        current = src.stdout.read(FRAME_BYTES)
                        source_frame += 1
                    if len(current) != FRAME_BYTES:
                        raise EOFError(f'unfinished screen action {item["id"]}')
                    if item["id"] not in SAMPLE_DIMENSIONS or i % 6 == 0:
                        sample = current
                    dest.stdin.write(sample)
                held = Image.open(ROOT / "shots" / f'{item["id"]}.png').convert("RGB").tobytes()
                if item["id"] == "g2":
                    for _ in range(max(0, round(5 * FPS) - lead - frames)):
                        dest.stdin.write(held)
                    lead = max(round(5 * FPS) - frames, lead)
                    saved_at = (cursor + lead + frames) / FPS
                    held = picture
                length = max(spoken, lead + frames)
                for _ in range(length - lead - frames):
                    dest.stdin.write(held)
            else:
                length = spoken
                for _ in range(length):
                    dest.stdin.write(picture)
            cursor += length
            timeline.append(dict(item, start=round(start, 3), seconds=length / FPS))
        # Drain the short recorder tail so it can close its pipe cleanly.
        while src.stdout.read(FRAME_BYTES):
            pass
    card_at = cursor / FPS
    duration = card_at + CARD_SECONDS
    (raw / "timeline.json").write_text(json.dumps({
        "duration": round(duration, 3), "card_at": round(card_at, 3),
        "save_cut_at": round(saved_at, 3), "lines": timeline,
    }, indent=2) + "\n")
    speech = array.array("h", [0]) * round(duration * RATE)
    for item in timeline:
        with wave.open(str(ROOT / "voice" / f'{item["id"]}.wav')) as line:
            assert (line.getframerate(), line.getnchannels(), line.getsampwidth()) == (RATE, 1, 2)
            samples = array.array("h", line.readframes(line.getnframes()))
        start = round((item["start"] + item["audio"]) * RATE)
        if any(speech[start:start + len(samples)]):
            raise ValueError(f'overlapping speech at {item["id"]}')
        speech[start:start + len(samples)] = samples
    with wave.open(str(raw / "speech.wav"), "wb") as wav:
        wav.setparams((1, 2, RATE, 0, "NONE", ""))
        wav.writeframes(speech.tobytes())
    print(f"Cut timeline: {duration:.2f}s", flush=True)

if __name__ == "__main__":
    make_edit()
