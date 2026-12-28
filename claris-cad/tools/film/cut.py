#!/usr/bin/env python3
"""Cut the live screen capture around its logged shots and lay in narration."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import subprocess
import wave

from take import FPS, SHOTS


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", *args], check=True)


def frame_count(source):
    result = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
        "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", source,
    ], text=True)
    return int(result.strip())


def picture(source, output, capture_fps, start, frames, shot, fade_in, fade_out):
    x, y, width, height = SHOTS[shot]
    scaled_height = 1040
    scaled_width = 2 * round(width * scaled_height / (2 * height))
    filters = [f"setpts=N/({FPS}*TB)"]
    if shot == "full":
        # Cover the guest clock and Finder indicators on wide shots.
        filters.append("drawbox=x=874:y=14:w=137:h=19:color=white:t=fill")
    filters.extend([
        f"crop={width}:{height}:{x}:{y}",
        f"scale={scaled_width}:{scaled_height}:flags=lanczos",
        "setsar=1",
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x202428",
    ])
    if fade_in:
        filters.append(f"fade=in:s=0:n={FPS // 2}:color=0x202428")
    if fade_out:
        filters.append(f"fade=out:s={frames - FPS}:n={FPS - 1}:color=0x202428")
    filters.append("format=yuv420p")
    ffmpeg(
        "-y", "-filter_threads", "2", "-ss", f"{start / capture_fps:.6f}", "-i", source,
        "-map", "0:v:0", "-frames:v", str(frames), "-r", str(FPS),
        "-an", "-vf", ",".join(filters),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-threads", "3",
        "-preset", "fast", "-crf", "17",
        "-g", "60", output,
    )


def join_voice(work, edit, start, frames, output):
    with wave.open(str(work / "audio" / "intro.wav")) as first:
        channels, width, rate, *_ = first.getparams()
    stride = channels * width
    mix = bytearray(round(frames * rate / FPS) * stride)
    for frame, cue in edit["voice"]:
        with wave.open(str(work / "audio" / (cue + ".wav"))) as line:
            if line.getparams()[:3] != (channels, width, rate):
                raise ValueError(f"Inconsistent narration format in {cue}")
            data = line.readframes(line.getnframes())
        offset = round(((frame - start) / FPS + 0.26) * rate) * stride
        if offset < 0 or offset + len(data) > len(mix):
            raise ValueError(f"Narration is outside the picture in {cue}")
        mix[offset:offset + len(data)] = data
    with wave.open(str(output), "wb") as sound:
        sound.setnchannels(channels)
        sound.setsampwidth(width)
        sound.setframerate(rate)
        sound.writeframes(mix)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    raw = work / "footage" / "live.mkv"
    edit = json.loads(work.joinpath("footage", "edit.json").read_text())
    cut_dir = work / "cut"
    cut_dir.mkdir(exist_ok=True)

    start = edit["voice"][0][0]
    second_cue = edit["voice"][1][0]
    end = edit["end"]
    # The capture process opens the X connection shortly after it is launched.
    capture_fps = edit.get("capture_fps", FPS)
    available = frame_count(raw)
    bias = max(0, end - available)
    if bias > capture_fps:
        raise ValueError(f"The screen capture is {bias} frames shorter than the take.")
    last_shot = edit["shots"][-1][0]
    teaser_frames = second_cue - start
    if end - last_shot < teaser_frames + 10:
        raise ValueError("The finished view is too short for the opening shot.")
    shots = [(last_shot + 8, teaser_frames, "result")]
    changes = [(second_cue, "sheet")]
    changes.extend((frame, shot) for frame, shot in edit["shots"] if frame > second_cue)
    stops = [frame for frame, _ in changes[1:]] + [end]
    shots.extend((frame, stop - frame, shot) for (frame, shot), stop in zip(changes, stops))

    parts = [cut_dir / f"{index:02d}.mp4" for index in range(len(shots))]
    with ThreadPoolExecutor(max_workers=3) as pool:
        tasks = [
            pool.submit(
                picture, raw, part, capture_fps, frame - bias, count, shot,
                index == 0, index == len(shots) - 1,
            )
            for index, (part, (frame, count, shot)) in enumerate(zip(parts, shots))
        ]
        for task in tasks:
            task.result()

    playlist = cut_dir / "picture.ffconcat"
    playlist.write_text("ffconcat version 1.0\n" + "".join(f"file {part.name}\n" for part in parts))
    voice = cut_dir / "narration.wav"
    join_voice(work, edit, start, end - start, voice)
    ffmpeg(
        "-y", "-f", "concat", "-safe", "1", "-i", playlist, "-i", voice,
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-af", "loudnorm=I=-16.5:TP=-1.5:LRA=5", "-ar", "48000",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
        args.output.resolve(),
    )


if __name__ == "__main__":
    main()
