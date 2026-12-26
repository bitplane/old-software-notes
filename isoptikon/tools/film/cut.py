#!/usr/bin/env python3
"""Cut the recorded window to the spoken cues and level the narration."""
from dataclasses import dataclass
from pathlib import Path
import json
import os
import re
import subprocess
import wave

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
WORK = Path("work")
SOUND = WORK / "wavs"
FPS = 30
END_FRAMES = 81
WIDE = "scale=1440:1080:flags=lanczos,pad=1920:1080:240:0:color=0x202020"
# Beginning and ending positions of the crop, followed by its width and height.
MOVES = {
    "a01": (86, 123, 112, 137, 544, 306),
    "b03": (60, 113, 85, 121, 650, 366),
    "b04": (76, 107, 85, 119, 648, 364),
    "b05": (170, 125, 187, 115, 560, 316),
    "b07": (12, 102, 36, 111, 696, 392),
    "b08": (0, 45, 5, 53, 668, 376),
    "c01": (111, 126, 134, 119, 610, 344),
    "c03": (168, 139, 194, 128, 563, 316),
    "c05": (211, 179, 235, 202, 476, 268),
    "c06": (220, 153, 242, 162, 473, 266),
    "d01": (249, 166, 267, 175, 446, 250),
}
BASE = ["nice", "-n", "10", "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error"]
VIDEO = ["-c:v", "libx264", "-preset", "veryfast", "-threads", "3", "-crf", "16",
         "-g", "60", "-bf", "0", "-pix_fmt", "yuv420p", "-r", str(FPS),
         "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-an", "-map_metadata", "-1"]

@dataclass
class Scene:
    chapter: str
    ident: str
    start: float
    end: float
    frames: int = 0

def ff(*args, timeout=100, **kwargs):
    return subprocess.run([*BASE, *map(str, args)], timeout=timeout, check=True, **kwargs)

def load():
    marks = {}
    scenes = {}
    for line in (WORK / "take.tsv").read_text().splitlines():
        parts = line.split("\t")
        match parts:
            case ["CLOCK", clock]:
                skew = float(clock) - float((WORK / "capture-clock").read_text())
            case ["START", ident, t, chapter]:
                s = scenes[ident] = Scene(chapter, ident, float(t) + skew, 0)
            case ["END", ident, t]:
                s = scenes[ident]
                s.end = float(t) + skew
                s.frames = max(1, round(s.end * FPS) - round(s.start * FPS))
            case ["MARK", label, t]:
                marks[label] = float(t) + skew
    return list(scenes.values()), marks

def framing(spec, duration):
    x1, y1, x2, y2, w, h = spec
    u = f"min(t/{duration:.3f},1)"
    return (f"crop={w}:{h}:x='{x1}+({x2-x1})*{u}':y='{y1}+({y2-y1})*{u}'"
            ",scale=1920:1080:flags=lanczos,setsar=1")

def crop_move(ident, duration):
    if ident not in MOVES:
        return WIDE + ",setsar=1"
    return framing(MOVES[ident], duration)

def encoded_scene(s, marks, dest):
    duration = s.frames / FPS
    frames = ["-frames:v", s.frames, *VIDEO, dest]
    if s.ident == "a01":
        ff("-loop", "1", "-framerate", FPS, "-i", "shots/take-slot.png",
           "-vf", crop_move(s.ident, duration), *frames)
        return
    if s.ident == "d03":
        # Keep the completed width prominent for the first sentence, then show the title being set.
        cut = 5.15
        ff("-ss", f"{s.start:.5f}", "-i", WORK / "drawing.mkv",
           "-filter_complex", f"[0:v]split[l][r];[l]trim=end={cut},setpts=PTS-STARTPTS,"
           f"{framing((252,162,271,172,450,254),cut)}[a];[r]trim=start={cut},"
           f"setpts=PTS-STARTPTS,{WIDE},setsar=1[b];[a][b]concat=n=2:v=1:a=0[out]",
           "-map", "[out]", *frames)
        return
    if s.ident == "d05":
        prefix = max(0.12, marks["save-dialog-visible"] - s.start - 0.32)
        after = marks["save-dialog-end"] - s.start + 0.20
        tail = s.end - s.start - after
        stretch = (duration - prefix) / tail
        ff("-ss", f"{s.start:.5f}", "-i", WORK / "drawing.mkv",
           "-filter_complex", f"[0:v]split[l][r];[l]trim=end={prefix:.4f},"
           f"setpts=PTS-STARTPTS[a];[r]trim=start={after:.4f}:end={s.end-s.start:.4f},"
           f"setpts={stretch:.6f}*(PTS-STARTPTS),tpad=stop_mode=clone:stop_duration=0.10[b];"
           f"[a][b]concat=n=2:v=1:a=0,{WIDE},setsar=1,fps=30[out]",
           "-map", "[out]", *frames)
        return
    ff("-ss", f"{s.start:.5f}", "-i", WORK / "drawing.mkv",
       "-vf", crop_move(s.ident, duration), *frames)

def card(dest):
    ff("-f", "lavfi", "-i", "color=c=0x202020:s=1920x1080:r=30",
       "-vf", "drawtext=font=DejaVu Sans Mono:text=Isoptikon 2.0:fontsize=105:"
       "fontcolor=white:x=(w-tw)/2:y=421,drawtext=font=DejaVu Sans Mono:"
       "text=Windows 95    1999:fontsize=44:fontcolor=white:x=(w-tw)/2:y=588",
       "-frames:v", END_FRAMES, *VIDEO, dest)

def make_voice(scenes):
    with wave.open(str(SOUND / "a01.wav")) as first:
        params = first.getparams()
    def zeros(n):
        return bytes(n * params.sampwidth * params.nchannels)
    with wave.open(str(WORK / "mix.wav"), "wb") as mix:
        mix.setparams(params)
        total_frames = 0
        for s in scenes:
            with wave.open(str(SOUND / f"{s.ident}.wav")) as part:
                assert part.getparams()[:3] == params[:3]
                count = part.getnframes()
                content = part.readframes(count)
            start = round(total_frames * params.framerate / FPS)
            total_frames += s.frames
            end = round(total_frames * params.framerate / FPS)
            lead = round(.12 * params.framerate)
            trail = end - start - lead - count
            if trail < 0:
                raise RuntimeError(f"Narration overruns the picture for {s.ident}: {-trail} samples")
            mix.writeframesraw(zeros(lead) + content + zeros(trail))
        mix.writeframesraw(zeros(round(END_FRAMES * params.framerate / FPS)))

def normalize():
    base = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    first = subprocess.run(
        ["nice", "-n", "10", "ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i",
         str(WORK / "mix.wav"), "-af", base + ":print_format=json", "-f", "null", "-"],
        text=True, capture_output=True, timeout=55, check=True,
    )
    m = json.loads(re.findall(r"\{[^{}]+\}", first.stderr)[-1])
    measured = ":".join(
        f"{a}={m[b]}" for a, b in zip(
            ("measured_I", "measured_LRA", "measured_TP", "measured_thresh", "offset"),
            ("input_i", "input_lra", "input_tp", "input_thresh", "target_offset"),
        )
    )
    return base + ":" + measured + ":linear=true"

def main():
    scenes, marks = load()
    make_voice(scenes)
    clips = WORK / "clips"
    clips.mkdir(exist_ok=True)
    sequence = []
    elapsed = 0
    timeline = ["chapter\tcue\tstart\tend\tcapture start\tcapture end"]
    for s in scenes:
        dest = clips / (s.ident + ".mp4")
        print(f"Cut {s.ident} {s.frames/FPS:.2f}s", flush=True)
        encoded_scene(s, marks, dest)
        sequence.append(dest)
        timeline.append(f"{s.chapter}\t{s.ident}\t{elapsed/FPS:.3f}\t{(elapsed+s.frames)/FPS:.3f}"
                        f"\t{s.start:.3f}\t{s.end:.3f}")
        elapsed += s.frames
    end = clips / "end.mp4"
    card(end)
    sequence.append(end)
    timeline.append(f"End card\tend\t{elapsed/FPS:.3f}\t{(elapsed+END_FRAMES)/FPS:.3f}\t\t")
    Path("plan/timeline.tsv").write_text("\n".join(timeline) + "\n")
    join_file = clips / "join.txt"
    join_file.write_text("".join(f"file '{path.name}'\n" for path in sequence))
    ff("-f", "concat", "-safe", "1", "-i", join_file, "-i", WORK / "mix.wav", "-map", "0:v:0",
       "-map", "1:a:0", "-c:v", "copy", "-af", normalize(), "-c:a", "aac", "-b:a", "160k",
       "-ar", "48000", "-map_metadata", "-1", "-movflags", "+faststart", "isoptikon.mp4", timeout=100)

if __name__ == "__main__":
    main()
