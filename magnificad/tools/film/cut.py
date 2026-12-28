#!/usr/bin/env python3
"""Cut the live cues, place narration and render a 1080p/30 master."""
from pathlib import Path
import subprocess
import sys
import wave

import numpy as np

WORK = Path(sys.argv[1]).resolve()
DESTINATION = Path(sys.argv[2]).resolve()
HERE = Path(__file__).resolve().parent
EDIT = WORK / "edit"
EDIT.mkdir(exist_ok=True)
DESTINATION.mkdir(parents=True, exist_ok=True)
RATE = 30
VOICE_LEAD = 0.72
SOURCE_TRIM = 0.40
SCRIPT_MTIME = max(Path(__file__).stat().st_mtime, (HERE / "script.tsv").stat().st_mtime)
CROPS = {
    "full": (888, 686, 56, 54),
    "menu": (888, 702, 56, 38),
    "info": (608, 342, 196, 216),
    "layers": (560, 316, 222, 231),
    "radius": (610, 424, 124, 68),
    "initial": (644, 420, 178, 174),
    "hero": (800, 504, 122, 127),
}

def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
                    "-threads", "2", "-filter_threads", "2", *map(str, args)], check=True)

def video_frames(path):
    count = subprocess.check_output(["ffprobe", "-v", "error", "-count_packets",
                                     "-select_streams", "v:0", "-show_entries",
                                     "stream=nb_read_packets", "-of", "csv=p=0", path])
    return int(count.strip())

def safe_menu_frames(source):
    # Compare the title's author-text pixels with the same strip in each
    # source frame. The Amiga replaces the strip while its menus are open.
    width, height = 90, 12
    command = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-threads", "2",
        "-i", str(source), "-an", "-filter_threads", "1",
        "-vf", f"crop={width}:{height}:302:40,format=gray",
        "-pix_fmt", "gray", "-f", "rawvideo", "pipe:1",
    ]
    frames = np.frombuffer(subprocess.check_output(command), dtype=np.uint8)
    frames = frames.reshape(-1, width * height)
    dark_glyphs = frames[0] < 72
    if dark_glyphs.sum() < 40:
        raise ValueError(f"Cannot identify the native screen title in {source.name}")
    changed = np.mean(frames[:, dark_glyphs] > 140, axis=1) > 0.40
    transitions = np.flatnonzero(np.diff(np.r_[False, changed, False]))
    spans = [(a + 1, b - 2) for a, b in zip(transitions[::2], transitions[1::2])
             if b - a >= 5]
    if not spans:
        raise ValueError(f"No held menu found in {source.name}")
    return "+".join(f"between(n,{a},{b})" for a, b in spans)


def cut_video(cue, framing):
    source = WORK / "takes" / f"{cue}.mkv"
    target = EDIT / f"{cue}.mp4"
    if target.exists() and target.stat().st_mtime > max(
            source.stat().st_mtime, SCRIPT_MTIME):
        return target, video_frames(target)
    width, height, left, top = CROPS[framing]
    filters = [f"crop={width}:{height}:{left}:{top}"]
    if framing == "menu":
        visible = safe_menu_frames(source)
        filters.append(f"drawbox=x=0:y=0:w=iw:h=16:color=0xa7a7a7:t=fill:enable='not({visible})'")
    filters.extend([
        f"trim=start={SOURCE_TRIM}",
        "setpts=PTS-STARTPTS",
        "fps=30",
        "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=lanczos",
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x202429",
        "setsar=1",
        "format=yuv420p",
    ])
    ffmpeg("-i", source, "-an", "-vf", ",".join(filters), "-c:v", "libx264",
           "-threads", "3", "-preset", "veryfast", "-crf", "17", "-g", "60", target)
    return target, video_frames(target)

def timestamp(frames):
    seconds = frames / RATE
    return f"{int(seconds//60):02d}:{seconds%60:06.3f}"

rows = [line.split("\t", 2) for line in (HERE / "script.tsv").read_text().splitlines()]
if len(sys.argv) > 3:
    requested = set(sys.argv[3:])
    rows = [row for row in rows if row[0] in requested]

timeline = []
clips = []
frame = 0
for cue, framing, speech in rows:
    clip, frames = cut_video(cue, framing)
    clips.append(clip)
    timeline.append((cue, frame, frames, speech))
    frame += frames
    print(cue, timestamp(frame), flush=True)

with (EDIT / "picture.txt").open("w") as out:
    for clip in clips:
        out.write(f"file '{clip.name}'\n")

with wave.open(str(EDIT / "narration.wav"), "wb") as master:
    sample_rate = 22050
    master.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
    for cue, first_frame, frames, _ in timeline:
        start = round(first_frame * sample_rate / RATE)
        end = round((first_frame + frames) * sample_rate / RATE)
        lead = round(VOICE_LEAD * sample_rate)
        with wave.open(str(WORK / "voice" / f"{cue}.wav")) as voice:
            if (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) != (1, 2, sample_rate):
                raise ValueError(f"Unexpected voice format for {cue}")
            speech_frames = voice.getnframes()
            remaining = end - start - lead - speech_frames
            if remaining < 0:
                raise ValueError(f"Picture cue {cue} is shorter than the narration")
            master.writeframes(b"\0" * (2 * lead))
            master.writeframes(voice.readframes(speech_frames))
            master.writeframes(b"\0" * (2 * remaining))

with (DESTINATION / "timeline.tsv").open("w") as out:
    out.write("Start\tEnd\tCue\tNarration\n")
    for cue, start, frames, words in timeline:
        out.write(f"{timestamp(start)}\t{timestamp(start+frames)}\t{cue}\t{words}\n")

final = DESTINATION / "magnificad.mp4"
ffmpeg("-f", "concat", "-safe", "0", "-i", EDIT / "picture.txt", "-i", EDIT / "narration.wav",
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
       "-af", "highpass=f=70,loudnorm=I=-16.5:TP=-2.5:LRA=6,aresample=48000",
       "-movflags", "+faststart", "-metadata", "title=A washhouse thermometer board in MagnifiCAD 1.2",
       final)
