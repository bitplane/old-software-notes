"""Cut the captured takes, mix the narration, and export the review MP4."""
import argparse
import json
from pathlib import Path
import subprocess
import wave

from array import array

FPS = 30
RATE = 22050


def run(*arguments):
    subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", *map(str, arguments)],
        check=True,
    )


def frame(seconds):
    return round(seconds * FPS)


def render(takes, build, shots):
    clips = []
    for index, shot in enumerate(shots):
        clip = build / f"shot-{index:02d}.mp4"
        start, end = map(frame, (shot["start"], shot["end"]))
        filters = []
        if "crop" in shot:
            x, y, width, height = shot["crop"]
            filters.append(f"crop={width}:{height}:{x}:{y}:exact=1")
        filters.extend([
            "scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2:flags=lanczos",
            "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x191c20",
            "setsar=1", "format=yuv420p",
        ])
        if "fade" in shot:
            filters.append(f"fade=out:s={end-start-shot['fade']}:n={shot['fade']}")
        run(
            "-ss", start / FPS, "-i", takes / f"{shot['take']}.mkv",
            "-map", "0:v:0", "-frames:v", end - start, "-vf", ",".join(filters),
            "-r", FPS, "-c:v", "libx264", "-preset", "fast", "-crf", "17", "-threads", "4", clip,
        )
        clips.append(clip)
    concat = build / "video.ffconcat"
    concat.write_text("ffconcat version 1.0\n" + "".join(f"file {clip.name}\n" for clip in clips))
    return concat


def create_narration(shots, voice, audio_dir, output):
    frames = sum(frame(shot["end"]) - frame(shot["start"]) for shot in shots)
    track = array("h", [0]) * round(frames * RATE / FPS)
    used_through = 0
    for cue, take, time in voice:
        before = 0
        for shot in shots:
            if shot["take"] == take and shot["start"] <= time < shot["end"]:
                position = (before + frame(time) - frame(shot["start"])) / FPS
                break
            before += frame(shot["end"]) - frame(shot["start"])
        else:
            raise ValueError(f"No picture at cue {cue}, {take} {time}s")
        offset = round(position * RATE)
        with wave.open(str(audio_dir / f"{cue}.wav")) as audio:
            if (audio.getnchannels(), audio.getsampwidth(), audio.getframerate()) != (1, 2, RATE):
                raise ValueError(f"Unexpected audio format for cue {cue}")
            samples = array("h", audio.readframes(audio.getnframes()))
        if offset < used_through or offset + len(samples) > len(track):
            raise ValueError(f"Cue {cue} overlaps another read or runs past the end of the picture")
        track[offset:offset + len(samples)] = samples
        used_through = offset + len(samples)
        print(f"{position:6.2f}–{used_through / RATE:6.2f}  {cue}", flush=True)
    with wave.open(str(output), "wb") as audio:
        audio.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        audio.writeframes(track.tobytes())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("takes", type=Path)
    parser.add_argument("audio", type=Path)
    parser.add_argument("build", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    edit = json.loads(Path(__file__).with_name("edit.json").read_text())
    args.build.mkdir(parents=True, exist_ok=True)
    audio = args.build / "narration.wav"
    create_narration(edit["shots"], edit["voice"], args.audio, audio)
    video = render(args.takes, args.build, edit["shots"])
    run(
        "-f", "concat", "-safe", 1, "-i", video, "-i", audio,
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-af", "loudnorm=I=-16.5:TP=-2.5:LRA=7", "-ar", "48000",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", args.output,
    )


if __name__ == "__main__":
    main()
