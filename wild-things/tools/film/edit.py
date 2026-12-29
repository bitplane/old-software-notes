#!/usr/bin/env python3
"""Cut the live capture, assemble its narration, and encode the 1080p film."""
import json
import re
import subprocess
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from shots import SHOTS

HERE = Path(__file__).resolve().parent
RATE = 48_000
FPS = 30
SAMPLES_PER_FRAME = RATE // FPS
FFMPEG = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y"]


def run(args):
    subprocess.run(args, check=True)


def render_slice(task):
    name, number, input_frame, frames, crop, edit_dir = task
    x, y, width, height = crop
    output = edit_dir / f"{name}-{number}.mp4"
    fit = (
        f"crop={width}:{height}:{x}:{y},"
        "scale=1920:1080:flags=lanczos:force_original_aspect_ratio=decrease:"
        "force_divisible_by=2,setsar=1,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x14181e"
    )
    run(FFMPEG + [
        "-ss", f"{input_frame / FPS:.6f}", "-threads", "2", "-i", str(HERE / "screen.mkv"),
        "-an", "-filter_threads", "2", "-vf", fit, "-r", str(FPS), "-frames:v", str(frames),
        "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-threads", "3", str(output),
    ])
    actual = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=nb_frames", "-of", "default=noprint_wrappers=1:nokey=1", str(output),
    ], text=True).strip()
    if actual != str(frames):
        raise RuntimeError(f"{name} part {number}: expected {frames} frames, got {actual}")
    print(f"cut {name} part {number}", flush=True)
    return output


def build_audio(timeline, output):
    with wave.open(str(output), "wb") as audio:
        audio.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        for name, *_ in SHOTS:
            shot = timeline[name]
            cue_pcm = subprocess.check_output(FFMPEG + [
                "-i", str(HERE / "voice" / f"{name}.wav"), "-ac", "1", "-ar", str(RATE),
                "-af", "highpass=f=70", "-f", "s16le", "pipe:1",
            ])
            lead = round(shot["voice_lead"] * RATE)
            trailing = shot["frames"] * SAMPLES_PER_FRAME - lead - len(cue_pcm) // 2
            if trailing < 0:
                raise RuntimeError(f"{name}: the narration is longer than its shot")
            audio.writeframes(b"\0\0" * lead + cue_pcm + b"\0\0" * trailing)


def get_gain(audio):
    result = subprocess.run([
        "ffmpeg", "-nostdin", "-hide_banner", "-i", str(audio),
        "-af", "ebur128=peak=true", "-f", "null", "-",
    ], capture_output=True, text=True, check=True)
    summary = result.stderr.rsplit("Summary:", 1)[1]
    loudness = float(re.search(r"I:\s+(-?[\d.]+) LUFS", summary).group(1))
    return -16.5 - loudness


def main():
    edit_dir = HERE / "edit"
    edit_dir.mkdir(exist_ok=True)
    timeline = json.loads((HERE / "timeline.json").read_text())
    tasks = []
    for name, crops, _ in SHOTS:
        shot = timeline[name]
        for number, (seconds, crop) in enumerate(crops):
            start = round(seconds * FPS)
            end = round(crops[number + 1][0] * FPS) if number + 1 < len(crops) else shot["frames"]
            tasks.append((name, number, shot["start"] + start, end - start, crop, edit_dir))
    with ThreadPoolExecutor(max_workers=3) as pool:
        clips = list(pool.map(render_slice, tasks))
    concat = edit_dir / "concat.txt"
    concat.write_text("".join(f"file '{clip.name}'\n" for clip in clips))
    audio = edit_dir / "narration.wav"
    build_audio(timeline, audio)
    gain = get_gain(audio)
    print(f"narration gain {gain:+.1f} dB", flush=True)
    run(FFMPEG + [
        "-f", "concat", "-safe", "0", "-i", str(concat), "-i", str(audio),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-af", f"volume={gain:.2f}dB,alimiter=limit=0.794:level=0:latency=1", "-c:a", "aac", "-b:a", "128k",
        "-map_metadata", "-1", "-movflags", "+faststart", str(HERE / "wild-things.mp4"),
    ])


if __name__ == "__main__":
    main()
