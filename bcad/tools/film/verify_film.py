"""Audit the finished video, line timings, and luminance transitions."""
from collections import deque
import json
from pathlib import Path
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
RATE = 22050
FPS = 30
MOVIE = Path(sys.argv[1]).resolve()
TIMELINE = json.loads((ROOT / "raw/timeline.json").read_text())

def ffmpeg(*args):
    return ["ffmpeg", "-hide_banner", "-loglevel", "error", "-threads", "2",
            "-i", str(MOVIE), *args]

def check_audio():
    decoded = subprocess.check_output(ffmpeg("-vn", "-ac", "1", "-ar", str(RATE),
                                             "-f", "s16le", "-"), timeout=45)
    audio = np.frombuffer(decoded, dtype="<i2").astype(np.float32)
    margins = []
    scores = []
    end = 0
    for item in TIMELINE["lines"]:
        at = item["start"] + item["audio"]
        margins.append(at - end)
        end = at + item["voice"]
        with wave.open(str(ROOT / "voice" / f'{item["id"]}.wav')) as line:
            samples = np.frombuffer(line.readframes(line.getnframes()), dtype="<i2").astype(np.float32)
        start = round(at * RATE)
        tolerance = 176
        stride = 4
        reference = samples[::stride]
        window = audio[start - tolerance:start + len(samples) + tolerance:stride]
        similarity = np.correlate(window, reference, "valid")
        best = int(similarity.argmax())
        clip = window[best:best + len(reference)]
        score = similarity[best] / (np.linalg.norm(reference) * np.linalg.norm(clip))
        scores.append(score)
        offset = (best * stride - tolerance) / RATE
        print(f'{item["id"]} at {at:6.2f}s: matching speech {score:.3f}, offset {offset:+.4f}s')
    margins.append(TIMELINE["duration"] - end)
    print(f"Longest interval between lines or at an end: {max(margins):.2f}s")
    assert min(scores) > .90 and max(margins) < 12

def check_flashes():
    width, height = 192, 108
    fmt = ("-an", "-filter_threads", "1", "-vf", "scale=192:108:flags=area",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-")
    process = subprocess.Popen(ffmpeg(*fmt), stdout=subprocess.PIPE)
    coefficient = np.array([.2126, .7152, .0722], np.float32)
    s = np.arange(256, dtype=np.float32) / 255
    linear = np.where(s <= .04045, s / 12.92, ((s + .055) / 1.055) ** 2.4)
    window = deque()
    count = np.zeros((height, width), dtype=np.int16)
    direction = np.zeros_like(count)
    peak = 0
    affected = []
    high = low = None
    frame_size = width * height * 3
    for index in range(round((TIMELINE["duration"] + 2) * FPS)):
        data = process.stdout.read(frame_size)
        if not data:
            break
        assert len(data) == frame_size
        rgb = np.frombuffer(data, np.uint8).reshape(height, width, 3)
        luminance = np.sum(linear[rgb] * coefficient, axis=2)
        if high is None:
            high = luminance.copy()
            low = luminance.copy()
        up = (luminance - low >= .1) & (direction <= 0) & (low < .8)
        down = (high - luminance >= .1) & (direction >= 0) & (luminance < .8)
        change = up | down
        direction[up] = 1
        direction[down] = -1
        high = np.where(change, luminance, np.maximum(high, luminance))
        low = np.where(change, luminance, np.minimum(low, luminance))
        window.append(change)
        count += change
        if len(window) > FPS:
            count -= window.popleft()
        maximum = int(count.max())
        if maximum > 6:
            affected.append(index)
        if maximum > peak:
            peak = maximum
            y, x = np.unravel_index(count.argmax(), count.shape)
            print(f"Peak {peak} luminance turns at {index / FPS:.2f}s, sample {x}, {y}")
    process.stdout.close()
    assert process.wait(timeout=10) == 0
    if affected:
        runs = np.split(affected, np.flatnonzero(np.diff(affected) > 1) + 1)
        for run in runs:
            print(f"Excess turns in window ending {run[0] / FPS:.2f}–{run[-1] / FPS:.2f}s")
    return peak

def stills():
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    moments = []
    for item in TIMELINE["lines"]:
        moments.extend([(item["id"], item["start"] + 3.0),
                        (item["id"], item["start"] + item["seconds"] - .45)])
    moments += [("save", TIMELINE["save_cut_at"] + .4), ("end", TIMELINE["card_at"] + 1)]
    for i in range(0, len(moments), 12):
        sheet = Image.new("RGB", (480 * 3, 296 * 4), "#15151b")
        labels = ImageDraw.Draw(sheet)
        for j, (name, at) in enumerate(moments[i:i + 12]):
            data = subprocess.check_output([
                "ffmpeg", "-hide_banner", "-loglevel", "error", "-threads", "2",
                "-ss", f"{at:.3f}", "-i", str(MOVIE), "-frames:v", "1",
                "-filter_threads", "1", "-vf", "scale=480:270:flags=area",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-",
            ], timeout=12)
            x, y = (j % 3) * 480, (j // 3) * 296
            sheet.paste(Image.frombytes("RGB", (480, 270), data), (x, y))
            labels.text((x + 8, y + 273), f"{name}   {at:.2f}s", fill="white", font=font)
        sheet.save(ROOT / "review" / f"film-{i // 12 + 1}.png")

if __name__ == "__main__":
    check_audio()
    stills()
    peak = check_flashes()
    print(f"Peak: {peak} turns in a second")
    sys.exit(peak > 6)
