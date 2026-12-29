#!/usr/bin/env python3
"""Frame the live take and mix the workshop narration into the delivery MP4."""

import json
import subprocess
import sys
from pathlib import Path

from take import FPS, LEAD_IN

# Source crop and output scale. Outside each crop, use black pillar bars.
WIDE = (640, 480, 0, 0, 1440, 1080)
PATCHES = (400, 316, 4, 36, 1200, 948)
DIMENSIONS = (480, 258, 84, 106, 1920, 1032)
DRAFT = (512, 356, 98, 88, 1536, 1068)
QUILT = (270, 270, 266, 125, 1080, 1080)
LOUDNESS = "loudnorm=I=-16.5:TP=-2.5:LRA=7"
# On this take, replace the partial Draft Mode repaints with the next complete frame.
DRAFT_OPEN = (5558, 5563)
DRAFT_CLOSE = (5794, 5798)


def ffmpeg(*args):
    return subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", *map(str, args)], check=True,
    )


def delivery(work, output):
    timing = json.loads((work / "timing.json").read_text())
    cue = {name: item["start"] for name, item in timing["cues"].items()}
    framings = [
        (0, WIDE, 0),
        (round((cue["line"] - 0.15) * FPS), PATCHES, 0),
        (round((cue["repeat"] - 0.15) * FPS), WIDE, 0),
        (round((cue["count"] - 0.15) * FPS), DIMENSIONS, 0),
        (round((cue["apply"] - 0.15) * FPS), WIDE, 0),
        (DRAFT_OPEN[0], DRAFT, DRAFT_OPEN[1] - DRAFT_OPEN[0]),
        (DRAFT_CLOSE[0], WIDE, DRAFT_CLOSE[1] - DRAFT_CLOSE[0]),
        (round((cue["end"] - 0.15) * FPS), QUILT, 0),
    ]
    end_frames = [frame for frame, _, _ in framings[1:]]
    end_frames.append(round(timing["duration"] * FPS))
    cut_dir = work / "cut"
    cut_dir.mkdir(exist_ok=True)
    playlist = []
    for index, ((begin, crop, skip), end) in enumerate(zip(framings, end_frames, strict=True)):
        width, height, x, y, out_width, out_height = crop
        filters = (
            f"crop={width}:{height}:{x}:{y},"
            f"scale={out_width}:{out_height}:flags=neighbor:out_color_matrix=bt709:out_range=tv,"
            "format=yuv420p,"
            "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
        )
        if skip:
            filters += f",tpad=start_mode=clone:start={skip}"
        clip = f"shot-{index:02d}.mp4"
        ffmpeg(
            "-v", "error", "-y", "-ss", f"{LEAD_IN + (begin + skip) / FPS:.7f}",
            "-i", work / "capture.mkv", "-an", "-filter_threads", 2, "-vf", filters,
            "-frames:v", end - begin, "-r", FPS, "-c:v", "libx264", "-threads", 6,
            "-preset", "fast", "-tune", "animation", "-crf", 16, "-pix_fmt", "yuv420p",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-video_track_timescale", 30000, cut_dir / clip,
        )
        playlist.extend([f"file '{clip}'", f"duration {(end - begin) / FPS:.8f}"])
        print(f"Cut {clip} at {begin / FPS:.2f} seconds", flush=True)

    manifest = cut_dir / "shots.ffconcat"
    manifest.write_text("ffconcat version 1.0\n" + "\n".join(playlist) + "\n")
    ffmpeg(
        "-v", "error", "-n", "-f", "concat", "-i", manifest,
        "-i", work / "narration.wav", "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "copy", "-af", f"{LOUDNESS},apad", "-c:a", "aac", "-b:a", "128k",
        "-ar", 48000, "-shortest", "-movflags", "+faststart", "-metadata",
        "title=Nine apples in PCQuilt for Windows 1.0 Demo", output,
    )


if __name__ == "__main__":
    delivery(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
