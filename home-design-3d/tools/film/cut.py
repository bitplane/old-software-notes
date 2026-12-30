#!/usr/bin/env python3
"""Frame a captured Windows take and join it to the timed narration."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import wave

FILM = Path(__file__).resolve().parent.parent
FPS = 30
VOICE_DELAY = .35
DETAIL = {"opening": "480:270:56:144", "gap": "512:288:48:166"}
BASE = ["nice", "-n", "8", "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error"]
VIDEO = [
    "-an", "-c:v", "libx264", "-threads", "3", "-preset", "veryfast", "-crf", "16",
    "-g", "60", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709",
    "-color_primaries", "bt709", "-color_trc", "bt709",
]


def ff(*args):
    subprocess.run([*BASE, *map(str, args)], check=True)


def video_filter(ident):
    matrix = "flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709"
    if ident in DETAIL:
        return f"crop={DETAIL[ident]},scale=1920:1080:{matrix},setsar=1"
    crop = "crop=560:420:20:20," if ident == "roof_check" else ""
    return f"{crop}scale=1440:1080:{matrix},pad=1920:1080:240:0:color=0x202020,setsar=1"


def voice_track(cues, voice, output):
    with wave.open(str(voice / f"{cues[0][0]}.wav")) as first:
        params = first.getparams()
    rate = params.framerate
    with wave.open(str(output), "wb") as track:
        track.setparams(params)
        first_frame = 0
        for ident, _, frames in cues:
            next_frame = first_frame + frames
            clip_space = round(next_frame * rate / FPS) - round(first_frame * rate / FPS)
            delay = round(VOICE_DELAY * rate)
            with wave.open(str(voice / f"{ident}.wav")) as clip:
                if clip.getparams()[:3] != params[:3]:
                    raise ValueError(f"Audio format changed on cue {ident}")
                remaining = clip_space - delay - clip.getnframes()
                if remaining < 0:
                    raise ValueError(f"Voice overflows cue {ident}")
                width = params.nchannels * params.sampwidth
                track.writeframesraw(bytes(delay * width))
                track.writeframesraw(clip.readframes(clip.getnframes()))
                track.writeframesraw(bytes(remaining * width))
            first_frame = next_frame


def normalize_voice(source, output):
    level = "aformat=channel_layouts=stereo,loudnorm=I=-16.5:TP=-3.5:LRA=7"
    command = [*BASE[:-1], "info", "-i", str(source), "-af", level + ":print_format=json",
               "-f", "null", "-"]
    measured = subprocess.run(command, stderr=subprocess.PIPE, text=True, check=True).stderr
    stats = json.loads(measured[measured.index("{"):measured.rindex("}") + 1])
    corrections = ":".join([
        f"measured_I={stats['input_i']}", f"measured_LRA={stats['input_lra']}",
        f"measured_TP={stats['input_tp']}", f"measured_thresh={stats['input_thresh']}",
        f"offset={stats['target_offset']}", "linear=true",
    ])
    ff("-i", source, "-af", f"{level}:{corrections}", "-ar", "48000", "-c:a", "pcm_s24le", output)


def cue_spans(take):
    timing = json.loads(take.with_suffix(".json").read_text())
    marks = [(ident, round(at * FPS)) for ident, at in timing["marks"]]
    ends = [frame for _, frame in marks[1:]] + [round(timing["end"] * FPS)]
    return [(ident, start, end - start) for (ident, start), end in zip(marks, ends, strict=True)]


def complete_segment(path, frames):
    if not path.is_file():
        return False
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True,
    )
    return result.returncode == 0 and result.stdout.strip() == str(frames)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path, help="raw .mkv with its matching cue-time .json")
    parser.add_argument("work", type=Path)
    parser.add_argument("--continuation", type=Path, action="append", default=[])
    parser.add_argument("--reuse-before", help="reuse complete encodes before the first changed cue")
    parser.add_argument("--output", type=Path, default=FILM / "home-design-3d.mp4")
    args = parser.parse_args()

    cut = args.work / "cut"
    cut.mkdir(parents=True, exist_ok=True)
    segments = []
    cues = []
    reuse = args.reuse_before is not None
    for take in [args.take, *args.continuation]:
        for ident, start, frames in cue_spans(take):
            output = cut / f"{ident}.mp4"
            if ident == args.reuse_before:
                reuse = False
            if not (reuse and complete_segment(output, frames)):
                print(f"Cutting {ident}", flush=True)
                ff("-filter_threads", "2", "-ss", f"{start / FPS:.6f}", "-i", take,
                   "-vf", video_filter(ident), "-frames:v", frames, *VIDEO, "-video_track_timescale", "30000", output)
                if not complete_segment(output, frames):
                    raise RuntimeError(f"Frame count did not match the cue length for {ident}")
            segments.append(f"file {output.name}\nduration {frames / FPS:.6f}")
            cues.append((ident, start, frames))
    (cut / "video.ffconcat").write_text("ffconcat version 1.0\n" + "\n".join(segments) + "\n")
    voice_track(cues, args.work / "voice", cut / "voice.wav")
    normalize_voice(cut / "voice.wav", cut / "leveled.wav")
    out = args.output.resolve()
    staged = out.with_suffix(".staged.mp4")
    ff("-f", "concat", "-safe", "0", "-i", cut / "video.ffconcat", "-i", cut / "leveled.wav",
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
       "-ac", "2", "-map_metadata", "-1", "-metadata", "title=A bicycle repair shed in Home Design 3D 2.0",
       "-movflags", "+faststart", staged)
    os.replace(staged, out)


if __name__ == "__main__":
    main()
