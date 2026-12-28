"""Check the master and make a review sheet from its actual decoded frames."""
import argparse
import json
from pathlib import Path
import subprocess


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout


def verify(movie, folder):
    folder.mkdir(parents=True, exist_ok=True)
    details = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_chapters",
                             "-show_format", "-of", "json", movie))
    video = next(stream for stream in details["streams"] if stream["codec_type"] == "video")
    audio = next(stream for stream in details["streams"] if stream["codec_type"] == "audio")
    assert (video["width"], video["height"], video["avg_frame_rate"]) == (1920, 1080, "30/1")
    assert abs(float(video["duration"]) - float(audio["duration"])) < 0.08
    seconds = []
    for chapter in details["chapters"]:
        start = float(chapter["start_time"])
        end = float(chapter["end_time"])
        seconds.extend([start + (end-start) * 0.35, start + (end-start) * 0.82])

    tiles = []
    for index, second in enumerate(seconds, 1):
        shot = folder / f"frame-{index:02}.png"
        run("ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(second), "-i", movie,
            "-frames:v", "1", "-vf", "scale=480:270", shot)
        tiles.append(shot)
    run("montage", *tiles, "-tile", "4x", "-geometry", "+3+3", "-background", "#252525",
        folder / "review.png")
    subprocess.run(["ffmpeg", "-hide_banner", "-v", "error", "-xerror", "-i", movie,
                    "-f", "null", "-"], check=True)
    print(f"{details['format']['duration']} sec · {video['nb_frames']} frames · {len(seconds)} stills")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("movie", type=Path)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    verify(args.movie, args.folder)
