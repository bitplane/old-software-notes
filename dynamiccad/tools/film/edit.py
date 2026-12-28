#!/usr/bin/env python3
"""Cut the two rolls, place the voice cues and make the 1080p master."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
RATE = 22050
FRAMES = {
    "whole": (854, 540, 0, 0),
    "dialog": (480, 270, 0, 0),
    "hole": (384, 216, 8, 120),
    "width": (736, 414, 6, 126),
}
CHAPTERS = {
    "a1": "The old plate",
    "b1": "Set up the drawing",
    "c1": "Clip the shoulders",
    "d1": "Lay out the slot",
    "e1": "Match the holes",
    "f1": "Measure and letter",
    "g1": "Save and reopen",
}


def ffmpeg(*args, capture=False):
    return subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-v", "info" if capture else "error",
         "-y", *map(str, args)],
        check=True, capture_output=capture, text=True,
    )


def times(events):
    cutoff = next(event["time"] for event in events if event["kind"] == "end")
    return (
        [event for event in events if event["kind"] == "cue"],
        [event for event in events if event["kind"] == "frame"],
        cutoff,
    )


def write_audio(path, voice, cues, frames):
    silence = bytearray(round(frames * RATE / FPS) * 2)
    for frame, name in cues:
        with wave.open(str(voice / f"{name}.wav")) as source:
            if (source.getnchannels(), source.getsampwidth(), source.getframerate()) != (
                    1, 2, RATE):
                raise RuntimeError(f"Unexpected WAV format in {name}.wav.")
            samples = source.readframes(source.getnframes())
        start = round(frame * RATE / FPS) * 2
        if start + len(samples) > len(silence):
            raise RuntimeError(f"Narration cue {name} extends beyond the picture.")
        silence[start:start + len(samples)] = samples
    with wave.open(str(path), "wb") as track:
        track.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        track.writeframes(silence)


def make_chapters(path, title, cues, length):
    starts = [(0, CHAPTERS["a1"])]
    starts += [(frame, CHAPTERS[name]) for frame, name in cues
               if name in CHAPTERS and name != "a1"]
    blocks = [";FFMETADATA1", f"title={title}"]
    for (start, name), (stop, _) in zip(starts, starts[1:] + [(length, "")]):
        blocks += ["[CHAPTER]", f"TIMEBASE=1/{FPS}", f"START={start}",
                   f"END={stop}", f"title={name}"]
    path.write_text("\n".join(blocks) + "\n")


def show_script(path, cues):
    script = Path(__file__).with_name("narration.txt")
    sentences = {}
    for line in script.read_text().splitlines():
        if line and not line.startswith("#"):
            _, cue, speech = (token.strip() for token in line.split("|", 2))
            sentences[cue] = speech
    with path.open("w") as out:
        print("A letter-box faceplate in DynamicCAD Rev 2.10\n", file=out)
        for frame, cue in cues:
            seconds = round(frame / FPS)
            time = f"{seconds//60:02d}:{seconds%60:02d}"
            if cue in CHAPTERS:
                print(f"\n{CHAPTERS[cue]}\n", file=out)
            print(f"{time}  {sentences[cue]}", file=out)


def cut(args):
    scratch = args.scratch.resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    clips = []
    speech = []
    total = 0
    for name in ("opening", "build"):
        cues, reframes, cutoff = times(json.loads(
            (args.rolls / f"{name}.json").read_text()))
        end = round(cutoff * FPS)
        speech.extend((total + round(cue["time"] * FPS), cue["value"]) for cue in cues)
        for event, next_event in zip(reframes, reframes[1:] + [{"time": cutoff}]):
            start = round(event["time"] * FPS)
            stop = min(end, round(next_event["time"] * FPS))
            w, h, x, y = FRAMES[event["value"]]
            chain = f"crop={w}:{h}:{x}:{y},scale=-2:1080:flags=neighbor"
            chain += ",pad=1920:1080:(ow-iw)/2:0:color=0x171717,setsar=1"
            if name == "build" and stop == end:
                chain += f",fade=t=out:s={stop-start-18}:n=17:color=0x171717"
            clip = scratch / f"{len(clips):02d}.mp4"
            print(f"{name} {start/FPS:6.2f}–{stop/FPS:6.2f} {event['value']}",
                  flush=True)
            ffmpeg("-ss", f"{start/FPS:.8f}", "-i", args.rolls / f"{name}.mkv",
                   "-an", "-filter_threads", "2", "-vf", chain, "-r", FPS,
                   "-frames:v", stop-start, "-pix_fmt", "yuv420p",
                   "-c:v", "libx264", "-threads", "4", "-preset", "fast",
                   "-crf", "15", clip)
            clips.append((clip, stop - start))
        total += end
    # Concat paths are relative and numeric.
    playlist = scratch / "picture.ffconcat"
    playlist.write_text("ffconcat version 1.0\n" +
                        "".join(f"file {p.name}\nduration {frames/FPS:.9f}\n"
                                for p, frames in clips))
    audio = scratch / "narration.wav"
    write_audio(audio, args.voice, speech, total)
    analysis = ffmpeg("-i", audio, "-af",
                      "loudnorm=I=-16.5:TP=-2:LRA=6:print_format=json",
                      "-f", "null", "-", capture=True)
    measured = json.loads(re.findall(r"\{[^{}]+\}", analysis.stderr)[-1])
    gain = -16.5 - float(measured["input_i"])
    audio_filter = f"volume={gain:.2f}dB,alimiter=limit=0.794:level=false:latency=true"
    metadata = scratch / "chapters.txt"
    make_chapters(metadata, "A letter-box faceplate in DynamicCAD Rev 2.10 (Amiga, 1986)",
                  speech, total)
    ffmpeg("-f", "concat", "-i", playlist, "-i", audio, "-i", metadata,
           "-map", "0:v", "-map", "1:a", "-map_metadata", "2", "-map_chapters", "2",
           "-c:v", "copy", "-af", audio_filter, "-c:a", "aac", "-b:a", "128k",
           "-ar", "48000", "-metadata:s:a:0", "language=eng",
           "-movflags", "+faststart", args.output)
    show_script(args.output.with_name("script.txt"), speech)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rolls", type=Path)
    parser.add_argument("voice", type=Path)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("output", type=Path)
    cut(parser.parse_args())


if __name__ == "__main__":
    main()
