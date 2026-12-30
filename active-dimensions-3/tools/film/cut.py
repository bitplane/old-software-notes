#!/usr/bin/env python3
"""Align the narration to recorded cues and encode the enlarged program window."""
import argparse
from pathlib import Path
import subprocess
import tempfile
import wave

RATE = 22050
BASE_FILTER = "aresample=48000,pan=stereo|c0=c0|c1=c0"
LOUDNESS = "loudnorm=I=-16.5:TP=-1.5:LRA=7"


def make_voice(work, output):
    audio = bytearray()
    for line in (work / "timeline.tsv").read_text().splitlines():
        cue, offset, _duration = line.split("\t")
        with wave.open(str(work / "narration" / f"{cue}.wav")) as voice:
            if (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) != (1, 2, RATE):
                raise ValueError(f"Unexpected narration format for {cue}")
            start = 2 * round(float(offset) * RATE)
            if start < len(audio):
                raise ValueError(f"Overlapping narration at {cue}")
            audio.extend(bytes(start - len(audio)))
            audio.extend(voice.readframes(voice.getnframes()))
    with wave.open(str(output), "wb") as mix:
        mix.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        mix.writeframes(audio)


def repaint_filter(holds):
    if not holds:
        return "", "0:v"
    cuts = []
    next_frame = 0
    for hold in holds:
        first, last, reference = map(int, hold.split(":"))
        if not next_frame < first <= last:
            raise ValueError("Redraw holds must be ordered and separated")
        cuts.append(f"trim=start_frame={next_frame}:end_frame={first},setpts=PTS-STARTPTS")
        cuts.append(
            f"trim=start_frame={reference}:end_frame={reference + 1},setpts=PTS-STARTPTS,"
            f"tpad=stop={last - first}:stop_mode=clone"
        )
        next_frame = last + 1
    cuts.append(f"trim=start_frame={next_frame},setpts=PTS-STARTPTS")
    inputs = "".join(f"[clip{i}]" for i in range(len(cuts)))
    outputs = "".join(f"[segment{i}]" for i in range(len(cuts)))
    segments = "".join(f"[clip{i}]{cut}[segment{i}];" for i, cut in enumerate(cuts))
    graph = (
        f"[0:v]fps=30,split={len(cuts)}{inputs};{segments}"
        f"{outputs}concat=n={len(cuts)}:v=1:a=0,setpts=N/(30*TB)[repaired];"
    )
    return graph, "repaired"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--prologue", type=float, default=5.2)
    parser.add_argument("--hold", action="append", default=[], metavar="FIRST:LAST:REFERENCE",
                        help="Replace a redraw gap with a clean frame from the same take")
    args = parser.parse_args()
    source = args.work / "drawing.mkv"
    duration = float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(source)], text=True,
    ))
    if args.prologue and duration < 20:
        raise ValueError("Capture too short for the opening preview")
    resize = "scale=1478:1080:flags=neighbor,pad=1920:1080:(ow-iw)/2:0:color=0x171a20,setsar=1"
    repair, source_label = repaint_filter(args.hold)
    if args.prologue:
        # The final view previews the finished turning during the introduction.
        freeze = duration - 1.1
        video = (
            f"[{source_label}]split=2[preview][take];"
            f"[preview]trim=start={freeze:.3f}:duration=0.034,setpts=PTS-STARTPTS,"
            f"tpad=stop_mode=clone:stop_duration={args.prologue - 1/30:.3f}[lead];"
            f"[take]trim=start={args.prologue},setpts=PTS-STARTPTS[body];"
            f"[lead][body]concat=n=2:v=1:a=0,{resize},fps=30[v]"
        )
    else:
        video = f"[{source_label}]{resize},fps=30[v]"
    with tempfile.TemporaryDirectory(prefix="mix-", dir=args.work) as scratch:
        voice = Path(scratch) / "voice.wav"
        make_voice(args.work, voice)
        subprocess.run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-filter_complex_threads", "2",
            "-i", str(source), "-i", str(voice), "-filter_complex", repair + video,
            "-map", "[v]", "-map", "1:a",
            "-af", f"{BASE_FILTER},{LOUDNESS},aresample=48000,apad",
            "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-threads:v", "3",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
            "-movflags", "+faststart", "-t", str(duration), str(args.output),
        ], check=True)


if __name__ == "__main__":
    main()
