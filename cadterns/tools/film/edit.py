#!/usr/bin/env python3
"""Cut and master the recorded CADTERNS take at 1920 x 1080, 30 fps."""

import argparse
import json
from pathlib import Path
import subprocess
import wave

from take import CROPS

FPS = 30
RATE = 22050


def assemble_voice(work, timing, frames):
    track = bytearray(round(frames / FPS * RATE) * 2)
    for offset, clip in timing["speech"]:
        with wave.open(str(work / "voice" / Path(clip).name), "rb") as source:
            if (source.getframerate(), source.getnchannels(), source.getsampwidth()) != (RATE, 1, 2):
                raise ValueError(f"Unexpected PCM format in {clip}")
            pcm = source.readframes(source.getnframes())
        start = round(offset * RATE) * 2
        if start + len(pcm) > len(track):
            raise ValueError(f"Narration overruns the picture at {clip}")
        track[start:start + len(pcm)] = pcm
    output_path = work / "narration.wav"
    with wave.open(str(output_path), "wb") as output:
        output.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        output.writeframes(track)
    return output_path


def loudness_filter(narration):
    target = "loudnorm=I=-16.5:LRA=7:TP=-2"
    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostdin", "-i", str(narration),
        "-af", f"{target}:print_format=json", "-f", "null", "-",
    ], stderr=subprocess.PIPE, text=True, check=True)
    stats = json.loads(result.stderr[result.stderr.rfind("{"):result.stderr.rfind("}") + 1])
    return (
        f"{target}:measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}"
        f":measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}"
        f":offset={stats['target_offset']}:linear=true:print_format=summary"
    )


def video_graph(timing, frames):
    splits = len(timing["cuts"])
    inputs = "".join(f"[source{i}]" for i in range(splits))
    filters = [f"[0:v]fps={FPS},split={splits}{inputs}"]
    pre_roll = round(timing["pre_roll"] * FPS)
    boundaries = [round(offset * FPS) for offset, _ in timing["cuts"]] + [frames]
    for index, (_, view) in enumerate(timing["cuts"]):
        start = pre_roll + boundaries[index]
        end = pre_roll + boundaries[index + 1]
        x, y, width, height = CROPS[view]
        filters.append(
            f"[source{index}]trim=start_frame={start}:end_frame={end},setpts=PTS-STARTPTS,"
            f"crop={width}:{height}:{x}:{y}:exact=1,"
            "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:"
            "flags=lanczos+accurate_rnd:out_color_matrix=bt709,format=yuv420p,"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1[cut{index}]"
        )
    clips = "".join(f"[cut{i}]" for i in range(splits))
    filters.append(f"{clips}concat=n={splits}:v=1:a=0,"
                   f"fade=t=in:s=0:n=9,fade=t=out:s={frames - 12}:n=11[v]")
    return ";\n".join(filters)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    timing = json.loads((work / "timing.json").read_text())
    frames = round(timing["length"] * FPS)
    narration = assemble_voice(work, timing, frames)
    graph = work / "edit.ffgraph"
    graph.write_text(video_graph(timing, frames) + "\n")
    subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-n",
        "-threads", "4", "-i", str(work / "live.mkv"), "-i", str(narration),
        "-filter_complex_threads", "3", "-/filter_complex", str(graph),
        "-map", "[v]", "-map", "1:a", "-af", loudness_filter(narration),
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-threads", "6",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-r", str(FPS), "-fps_mode", "cfr", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
        "-movflags", "+faststart", str(args.output),
    ], check=True)


if __name__ == "__main__":
    main()
