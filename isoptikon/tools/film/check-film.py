#!/usr/bin/env python3
"""Measure the delivered cut, and make stills for checking every cue."""
from array import array
import csv
import json
import math
import os
from pathlib import Path
import re
import subprocess
import wave

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
CHECK = ROOT / "work" / "check"
CHECK.mkdir(parents=True, exist_ok=True)
FILM = ROOT / "isoptikon.mp4"

def run(*command, timeout=90):
    return subprocess.run(["nice", "-n", "10", *map(str, command)],
                          capture_output=True, timeout=timeout, check=True)

def ff(*args, timeout=90):
    return run("ffmpeg", "-y", "-nostdin", "-hide_banner", "-nostats", *args, timeout=timeout)

def video():
    data = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                          "-of", "json", FILM).stdout)
    v, a = data["streams"]
    assert (v["width"], v["height"], v["r_frame_rate"]) == (1920, 1080, "30/1")
    assert (a["channels"], a["sample_rate"]) == (2, "48000")
    length = float(data["format"]["duration"])
    print("Film duration", length)
    return length

def freezes(length):
    log = ff("-i", FILM, "-an", "-vf",
             "fps=10,scale=640:-1,freezedetect=n=0.0003:d=1.5", "-f", "null", "-").stderr.decode()
    (CHECK / "freeze.log").write_text(log)
    intervals = []
    start = None
    for name, value in re.findall(r"freeze_(start|end): ([\d.]+)", log):
        if name == "start":
            start = float(value)
        elif start is not None:
            intervals.append((start, float(value)))
            start = None
    if start is not None:
        intervals.append((start, length))
    total = sum(b - a for a, b in intervals)
    long = sorted([(b - a, a, b) for a, b in intervals if b - a > 5], reverse=True)
    print(f"Frozen {total:.2f}s of {length:.2f}s ({100*total/length:.1f}%).")
    print(f"Spans over 5s ({len(long)}):", [[round(x, 2) for x in p] for p in long])
    return intervals

def loudness():
    log = ff("-i", FILM, "-vn", "-af", "ebur128=peak=true,silencedetect=n=-45dB:d=1.5",
             "-f", "null", "-").stderr.decode()
    (CHECK / "sound.log").write_text(log)
    summary = log[log.rfind("Integrated loudness:"):]
    print(summary.split("[out#")[0].strip())
    spans = re.findall(r"silence_duration: ([\d.]+)", log)
    print("Longest quiet gap", max(map(float, spans), default=0.0))

def rms(samples, window):
    return [math.sqrt(sum(x*x for x in samples[i:i+window])/window)
            for i in range(0, len(samples)-window+1, window)]

def audio_cues(rows):
    with wave.open(str(ROOT / "work" / "mix.wav")) as mix:
        rate = mix.getframerate()
        expected = array("h", mix.readframes(mix.getnframes()))
    decoded_bytes = ff("-loglevel", "error", "-i", FILM, "-vn", "-ac", "1", "-ar", rate,
                       "-f", "s16le", "-").stdout
    actual = array("h", decoded_bytes)
    matches = []
    for row in rows:
        if row["cue"] == "end":
            continue
        lo = round(float(row["start"]) * rate)
        hi = round(float(row["end"]) * rate)
        x, y = rms(expected[lo:hi], rate//25), rms(actual[lo:hi], rate//25)
        eq = sum(a*b for a,b in zip(x,y)) / math.sqrt(sum(a*a for a in x)*sum(b*b for b in y))
        matches.append((row["cue"], eq))
    print(f"Narration envelope match across {len(matches)} cues, minimum {min(v for _,v in matches):.4f}")
    (CHECK/"narration-match.tsv").write_text("".join(f"{i}\t{eq:.6f}\n" for i,eq in matches))

def stills(rows):
    times = []
    for row in rows:
        start, end = map(float, (row["start"], row["end"]))
        for fraction in (0.30, 0.82):
            times.append((row["cue"], round(30*(start + fraction*(end-start)))))
    select = "+".join(f"eq(n\\,{frame})" for _, frame in times)
    ff("-loglevel", "error", "-i", FILM, "-an", "-vf", "select=" + select + ",scale=320:180",
       "-fps_mode", "vfr", "-q:v", "3", CHECK / "still-%03d.jpg")
    for i in range(0, len(times), 12):
        names = []
        for j, (cue, frame) in enumerate(times[i:i+12], i+1):
            names += ["-label", f"{cue}  {frame/30:.1f}s", CHECK / f"still-{j:03d}.jpg"]
        run("montage", "-font", "DejaVu-Sans", "-pointsize", "14", *names,
            "-tile", "4x", "-geometry", "320x180+4+6", CHECK / f"sheet-{i//12+1}.jpg")
    d03 = next(r for r in rows if r["cue"] == "d03")
    ff("-loglevel", "error", "-ss", float(d03["start"]) + 0.8, "-i", FILM, "-frames:v", "1",
       CHECK / "answer.png")
    ff("-loglevel", "error", "-ss", float(d03["start"]) + 0.8, "-i", FILM, "-vf", "scale=960:540",
       "-frames:v", "1", CHECK / "answer-half.png")

def label_height(filename, box):
    x, y, w, h = box
    pixels = run("convert", CHECK / filename, "-crop", f"{w}x{h}+{x}+{y}",
                 "-depth", "8", "rgb:-").stdout
    rows = [i // (3*w) for i in range(0, len(pixels), 3)
            if pixels[i] > 75 and pixels[i] > 1.6*max(pixels[i+1], pixels[i+2])
            and max(pixels[i+1], pixels[i+2]) < 105]
    return max(rows) - min(rows) + 1

if __name__ == "__main__":
    with (ROOT/"plan"/"timeline.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    duration = video()
    freezes(duration)
    loudness()
    audio_cues(rows)
    stills(rows)
    full = label_height("answer.png", (895, 430, 500, 230))
    half = label_height("answer-half.png", (447, 215, 250, 115))
    print(f"Width label {full}px at 1080p, {half}px at 960×540")
