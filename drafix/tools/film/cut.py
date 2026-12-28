#!/usr/bin/env python3
"""Assemble the Drafix tutorial from the screen recording and timed narration."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import wave


FPS = 30
DURATION = 348
TARGET = "I=-16.5:TP=-2:LRA=7"
# Time bands refer to the finished film. Crop rectangles use guest pixels.
SHOTS = [
    (0, 10, "crop=448:236:96:36,scale=1792:944:flags=neighbor"),
    (10, 200.5, "scale=1440:1080:flags=neighbor"),
    (200.5, 206.5, "crop=360:270:141:100,scale=1440:1080:flags=neighbor"),
    (206.5, 311.5, "scale=1440:1080:flags=neighbor"),
    (311.5, 318.6, "crop=360:270:139:105,scale=1440:1080:flags=neighbor"),
    (318.6, DURATION, "scale=1440:1080:flags=neighbor"),
]


def narration(script, directory, output):
    """Build one mono PCM timeline from the rendered voice lines."""
    rate = 22050
    voice = bytearray(DURATION * rate * 2)
    previous_end = 0
    for line in script.read_text().splitlines():
        if "|" not in line:
            continue
        timestamp, _ = line.split("|", 1)
        with wave.open(str(directory / f"{timestamp.strip()}.wav")) as cue:
            if (cue.getnchannels(), cue.getsampwidth(), cue.getframerate()) != (1, 2, rate):
                raise ValueError(f"Unexpected audio format in line at {timestamp}")
            samples = cue.readframes(cue.getnframes())
        start = round(float(timestamp) * rate) * 2
        end = start + len(samples)
        if start < previous_end or end > len(voice):
            raise ValueError(f"Narration overlap or overrun at {timestamp}")
        voice[start:end] = samples
        previous_end = end
    with wave.open(str(output), "wb") as track:
        track.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        track.writeframes(voice)


def loudness_filter(voice):
    measured = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(voice), "-af",
         f"loudnorm={TARGET}:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    ).stderr
    values = json.loads(measured[measured.rindex("{"):measured.rindex("}") + 1])
    fields = {"input_i": "I", "input_tp": "TP", "input_lra": "LRA", "input_thresh": "thresh"}
    settings = ":".join(f"measured_{key}={values[field]}" for field, key in fields.items())
    return f"loudnorm={TARGET}:{settings}:offset={values['target_offset']}:linear=true,aresample=48000"


def video_filter(preroll):
    split_inputs = "".join(f"[source{index}]" for index in range(len(SHOTS)))
    filters = [
        f"[0:v]trim=start={preroll},setpts=PTS-STARTPTS,fps={FPS},"
        f"split={len(SHOTS)}{split_inputs}"
    ]
    for index, (begin, end, framing) in enumerate(SHOTS):
        filters.append(
            f"[source{index}]trim=start_frame={round(begin * FPS)}:"
            f"end_frame={round(end * FPS)},setpts=PTS-STARTPTS,{framing},"
            f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p[picture{index}]"
        )
    pictures = "".join(f"[picture{index}]" for index in range(len(SHOTS)))
    filters.append(f"{pictures}concat=n={len(SHOTS)}:v=1:a=0[edited]")
    return ";".join(filters)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recording", type=Path)
    parser.add_argument("script", type=Path)
    parser.add_argument("voice_dir", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--preroll", type=float, default=1.0)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=Path.cwd()) as temporary:
        voice = Path(temporary) / "narration.wav"
        narration(args.script, args.voice_dir, voice)
        audio_filter = loudness_filter(voice)
        subprocess.run([
            "ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "warning",
            "-stats", "-filter_complex_threads", "2", "-i", str(args.recording), "-i", str(voice),
            "-filter_complex", video_filter(args.preroll),
            "-map", "[edited]", "-map", "1:a", "-map_metadata", "-1",
            "-af", audio_filter, "-c:v", "libx264", "-threads:v", "4",
            "-preset", "fast", "-crf", "16", "-c:a", "aac", "-b:a", "128k",
            "-movflags", "+faststart", str(args.output),
        ], check=True)


if __name__ == "__main__":
    main()
