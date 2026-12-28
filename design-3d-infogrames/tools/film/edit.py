#!/usr/bin/env python3
"""Cut the captured Amiga screen and mix the workshop narration."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import wave

from take import BUILD, REOPEN
from narrate import BUILD_LENGTH, REOPEN_LENGTH

WIDE = "1018:814:0:0"
INFO = "508:382:480:404"
TOP = "454:372:55:407"
FRONT = "454:367:55:42"
LEAD = 1.5

# Output timeline source intervals, in take seconds. The opening cutaway
# uses the finished perspective from the end of the build take.
# The audio for the cutaway stays on the opening narration.
CUT = [
    ("build", 0, 6, WIDE, 0),
    ("solid", 5.0, 15.0, WIDE, 6),
    ("build", 16, 33, WIDE, 16),
    ("build", 33, 51, WIDE, 33),
    ("build", 54, 67, WIDE, 54),
    ("build", 70, 80, WIDE, 70),
    ("build", 80, 106, INFO, 80),
    ("build", 108, 113, WIDE, 108),
    ("build", 113, 124, INFO, 113),
    ("duplicate", .8, 4.4, WIDE, 126),
    ("duplicate-confirm", .5, 8.9, WIDE, 129.6),
    ("inspect", .9, 6.2, WIDE, 150),
    ("inspect", 6.2, 12.9, INFO, 155.3),
    ("place", .9, 5.9, INFO, 162),
    ("place", 5.9, 13.9, WIDE, 167),
    ("spacing", .9, 11.9, WIDE, 178),
    ("bay", .9, 20.9, WIDE, 190),
    ("bay-view", .9, 5.9, FRONT, 216),
    ("bay-view", 5.9, 11.9, TOP, 221),
    ("save", .9, 15.9, WIDE, 229),
    ("angles", .9, 13.9, WIDE, 253),
    ("enlarge", .9, 13.9, WIDE, 269),
    ("solid", .9, 16.9, WIDE, 290),
    ("reopen", 0, 17, WIDE, BUILD_LENGTH),
    ("reopen", 20, 26, WIDE, BUILD_LENGTH + 20),
    ("reopen", 26, REOPEN_LENGTH, TOP, BUILD_LENGTH + 26),
]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y", *map(str, args)], check=True)


def take_segment(item, captured, clips, scratch):
    index, (source, begin, end, crop, _audio) = item
    path = scratch / f"shot-{index:02d}.mp4"
    frames = round((end - begin) * 30)
    folder = captured if source in ("build", "reopen") else clips
    preroll = LEAD if folder == captured else 0
    ffmpeg(
        "-ss", begin + preroll, "-i", folder / f"{source}.mkv",
        "-filter_threads", 2, "-vf",
        f"crop={crop},scale=-2:1080:flags=neighbor,setsar=1,pad=1920:1080:(ow-iw)/2:0",
        "-frames:v", frames, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-threads", 2, "-preset", "fast", "-crf", 16, "-g", 120,
        "-video_track_timescale", 30000, path,
    )
    measured = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=nb_frames", "-of", "csv=p=0", str(path),
    ], text=True).strip()
    if measured != str(frames):
        raise RuntimeError(f"{path.name} has {measured} frames, expected {frames}")
    print(f"{path.name}: {frames} frames", flush=True)
    return path


def cut_audio(narration, output):
    with wave.open(str(narration), "rb") as source, wave.open(str(output), "wb") as cut:
        cut.setparams(source.getparams())
        rate = source.getframerate()
        for _, begin, end, _, audio in CUT:
            source.setpos(round(audio * rate))
            cut.writeframes(source.readframes(round((end - begin) * rate)))


def transcript(path):
    all_cues = [(time, text) for time, text, _ in BUILD]
    all_cues += [(BUILD_LENGTH + time, text) for time, text, _ in REOPEN]
    elapsed = 0
    lines = []
    for _, begin, end, _, audio in CUT:
        for time, text in all_cues:
            cue = time + .45
            if audio <= cue < audio + end - begin:
                sec = int(elapsed + cue - audio)
                lines.append(f"{sec // 60:02}:{sec % 60:02}  {text}")
        elapsed += end - begin
    if len(lines) != len(all_cues):
        raise RuntimeError("A narration cue is missing in the edit")
    path.write_text("\n\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captured", type=Path)
    parser.add_argument("narration", type=Path)
    parser.add_argument("scratch", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("clips", type=Path, help="recorded editor scenes")
    args = parser.parse_args()
    args.scratch.mkdir(parents=True, exist_ok=True)
    cut_audio(args.narration, args.scratch / "cut.wav")
    transcript(args.output.with_name("narration.txt"))
    with ThreadPoolExecutor(max_workers=2) as pool:
        shots = list(pool.map(lambda item: take_segment(item, args.captured, args.clips, args.scratch), enumerate(CUT)))
    concat = args.scratch / "shots.txt"
    concat.write_text("".join(f"file '{shot.name}'\n" for shot in shots))
    ffmpeg(
        "-f", "concat", "-safe", 1, "-i", concat, "-i", args.scratch / "cut.wav",
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-af", "loudnorm=I=-16.5:TP=-2.0:LRA=5", "-ar", 48000, "-c:a", "aac", "-b:a", "160k",
        "-metadata", "title=Two loading-bay ramps in Design 3D 1.0 (Amiga, 1988)",
        "-movflags", "+faststart", args.output,
    )


if __name__ == "__main__":
    main()
