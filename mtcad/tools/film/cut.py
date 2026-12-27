#!/usr/bin/env python3
"""Cut the screen take, add English tool labels and mix the timed narration."""
import argparse
import concurrent.futures
import json
import os
from pathlib import Path
import re
import subprocess as sp
import wave

from PIL import Image, ImageDraw, ImageFont

FPS = 30
WIDTH, HEIGHT = 1920, 1080
PANE = (32, 36, 1450, 1008)
BG = "#111820"
RULE = "#3D5362"
ACCENT = "#6BD7DE"
TITLE = "#F4F6F4"
DETAIL = "#C4D0D3"
FONTS = Path("/usr/share/fonts/truetype/dejavu")
AFTER_SETTINGS = {
    "units": (0, 25, 1100, 774),
    "wall_tool": (0, 25, 1100, 774),
    "corner_tool": (58, 523, 458, 249),
    "partition_tool": (0, 25, 1100, 774),
    "door_tool": (0, 25, 1100, 774),
    "move_tool": (40, 280, 463, 494),
    "dim_tool": (0, 25, 1100, 774),
}
HEADINGS = {
    "intro": "The dairy vestibule", "units": "Set the units and sheet",
    "wall_tool": "Draw the walls", "door_tool": "Cut the door openings",
    "trough": "Try the trough and move it", "dim_tool": "Dimension the plan",
    "text_labels": "Letter and save the drawing",
}

def ffmpeg(*args, **kwargs):
    return sp.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
                   *map(str, args)], check=True, **kwargs)

def rectangle(source):
    _, _, w, h = source
    px, py, pw, ph = PANE
    factor = min(pw / w, ph / h, 2.55)
    sw, sh = round(w * factor / 2) * 2, round(h * factor / 2) * 2
    left = ((px + (pw - sw) // 2) // 2) * 2
    top = ((py + (ph - sh) // 2) // 2) * 2
    return left, top, sw, sh

def wrap(words, font, width):
    lines = [""]
    for word in words.split():
        trial = f"{lines[-1]} {word}".strip()
        if font.getlength(trial) <= width:
            lines[-1] = trial
        else:
            lines.append(word)
    return lines

def panel(path, rect, title, details):
    left, top, w, h = rect
    image = Image.new("RGBA", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    draw.rectangle((left - 2, top - 2, left + w + 1, top + h + 1), fill=RULE)
    draw.rectangle((left, top, left + w - 1, top + h - 1), fill=(0, 0, 0, 0))
    headline = ImageFont.truetype(str(FONTS / "DejaVuSans-Bold.ttf"), 44)
    note = ImageFont.truetype(str(FONTS / "DejaVuSans.ttf"), 27)
    x, y = 1516, 324
    draw.rectangle((x, y - 33, x + 46, y - 29), fill=ACCENT)
    for line in wrap(title, headline, 358):
        draw.text((x, y), line, font=headline, fill=TITLE, anchor="lt")
        y += 56
    y += 20
    for row in details.split("|"):
        for line in wrap(row, note, 358):
            draw.text((x, y), line, font=note, fill=DETAIL, anchor="lt")
            y += 36
        y += 13
    image.save(path)

def render(job):
    path, raw, start, count, crop, title, details = job
    overlay = path.with_suffix(".png")
    placement = rectangle(crop)
    panel(overlay, placement, title, details)
    sx, sy, w, h = crop
    ox, oy, sw, sh = placement
    filters = (
        f"[0:v]crop={w}:{h}:{sx}:{sy - 25},scale={sw}:{sh}:flags=lanczos,"
        f"setsar=1,pad={WIDTH}:{HEIGHT}:{ox}:{oy},format=yuv420p[screen];"
        "[screen][1:v]overlay=0:0:format=yuv420"
    )
    ffmpeg("-ss", f"{start/FPS:.6f}", "-threads", 2, "-i", raw, "-i", overlay,
           "-filter_complex_threads", 2, "-filter_complex", filters, "-an",
           "-frames:v", count, "-r", FPS, "-c:v", "libx264", "-threads", 3,
           "-preset", "veryfast", "-crf", 16, "-pix_fmt", "yuv420p", path)
    return count

def timecode(frame):
    seconds = frame // FPS
    return f"{seconds // 60:02d}:{seconds % 60:02d}"

def write_audio(work, cues, scenes, dest):
    position = 0
    sample_rate = 22050
    with wave.open(str(dest), "wb") as output:
        output.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
        for name, *_ in cues:
            size = round(scenes[name]["frames"] * sample_rate / FPS)
            with wave.open(str(work / "sound" / (name + ".wav"))) as line:
                assert (line.getnchannels(), line.getsampwidth(), line.getframerate()) == (1, 2, sample_rate)
                voice = line.readframes(line.getnframes())
            remainder = size - len(voice) // 2
            if remainder < 0:
                raise ValueError(f"{name} narration runs past the shot")
            output.writeframesraw(voice + b"\0\0" * remainder)
            position += size
    return position / sample_rate

def normalize(source, target):
    settings = "I=-16.5:TP=-1.5:LRA=7"
    measured = sp.run(["ffmpeg", "-hide_banner", "-i", str(source), "-af",
                       f"loudnorm={settings}:print_format=json", "-f", "null", "-"],
                      capture_output=True, text=True, check=True).stderr
    stats = json.loads(re.findall(r"\{[^{}]+\}", measured)[-1])
    values = ":".join(f"measured_{field}={stats['input_' + field]}"
                      for field in ("i", "tp", "lra", "thresh"))
    ffmpeg("-i", source, "-af",
           f"loudnorm={settings}:{values}:offset={stats['target_offset']}:linear=true",
           "-ar", 48000, "-c:a", "pcm_s16le", target)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("output", type=Path)
    ap.add_argument("--work", type=Path, default=Path(os.environ.get("MT_WORK", Path.cwd())))
    args = ap.parse_args()
    work = args.work.resolve()
    rendered = work / "cut"
    rendered.mkdir(exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)
    cues = json.loads(Path(__file__).with_name("cues.json").read_text())
    scenes = json.loads((work / "captures/take.json").read_text())
    trims = json.loads(Path(__file__).with_name("edit.json").read_text())
    speech = json.loads(Path(__file__).with_name("narration-beats.json").read_text())
    jobs, chapters, narration = [], [], []
    position = 0
    for name, _, _, title, details, words in cues:
        scene = scenes[name]
        raw = work / "captures" / scene.get("source", "take.mkv")
        with wave.open(str(work / "sound" / (name + ".wav"))) as clip:
            voice_seconds = clip.getnframes() / clip.getframerate()
        span = max(trims[name], scene["action_seconds"] + 1.3, voice_seconds + .55)
        scene["frames"] = min(scene["frames"], round(span * FPS))
        if name in speech:
            words = " ".join(phrase for _, phrase in speech[name])
        if name in HEADINGS:
            chapters.append((position, HEADINGS[name]))
        narration.append(f"[{timecode(position)}–{timecode(position + scene['frames'])} · {title}]\n\n{words}\n")
        start = scene["start"]
        shots = scene["shots"]
        if name in AFTER_SETTINGS:
            shots.append([round(scene["action_seconds"] * FPS), AFTER_SETTINGS[name]])
        if name == "save":
            # Frame the save command, the file name and the saved plan in turn.
            shots[0][1] = (0, 25, 720, 185)
            shots[1][1] = (0, 303, 620, 190)
            shots[2][1] = (0, 115, 1100, 659)
        for index, (at, crop) in enumerate(shots):
            end = shots[index + 1][0] if index + 1 < len(shots) else scene["frames"]
            dest = rendered / f"{len(jobs):03d}.mp4"
            jobs.append((dest, raw, start + at, end - at, crop, title, details))
        position += scene["frames"]

    assert all(job[3] > 0 for job in jobs)
    (rendered / "timeline.json").write_text(json.dumps(scenes, indent=2) + "\n")
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for index, frames in enumerate(pool.map(render, jobs), start=1):
            print(f"Shot {index}/{len(jobs)} · {frames} frames", flush=True)

    concat = rendered / "shots.txt"
    concat.write_text("\n".join(f"file '{job[0].name}'" for job in jobs) + "\n")
    script = args.output / "script.txt"
    script.write_text("\n".join(narration), encoding="utf-8")
    meta = rendered / "chapters.txt"
    metadata = [";FFMETADATA1", "title=A dairy boot-wash vestibule in MTcad 2.22 (Windows, 1998)"]
    for n, (at, label) in enumerate(chapters):
        end = chapters[n+1][0] if n+1 < len(chapters) else position
        metadata += ["[CHAPTER]", "TIMEBASE=1/30", f"START={at}", f"END={end}", f"title={label}"]
    meta.write_text("\n".join(metadata) + "\n")

    voice = rendered / "narration.wav"
    normalized = rendered / "normalized.wav"
    duration = write_audio(work, cues, scenes, voice)
    normalize(voice, normalized)
    ffmpeg("-f", "concat", "-safe", 1, "-i", concat, "-i", normalized, "-i", meta,
           "-map", "0:v", "-map", "1:a", "-map_metadata", 2, "-map_chapters", 2,
           "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-metadata:s:a:0", "language=eng",
           "-movflags", "+faststart", args.output / "mtcad.mp4")
    print(f"Film duration {duration:.2f}s")

if __name__ == "__main__":
    main()
