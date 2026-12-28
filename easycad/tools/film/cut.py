#!/usr/bin/env python3
"""Put the finished drawing first and synchronize the workshop narration."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile
import wave

from take import BEATS

FPS = 30
WIDTH = 1920
HEIGHT = 1080
VOICE_LEAD = .30


def ffmpeg(*args):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", *map(str, args)],
        capture_output=True, text=True
    )
    if result.returncode:
        raise RuntimeError(result.stderr)
    return result


def build(recorded, dest, transcript, tempo):
    timeline = json.loads((recorded / "timeline.json").read_text())
    # Discard the capture preroll preceding the first synchronized action.
    origin = float((recorded / "capture-origin.txt").read_text())
    offset = round(origin * FPS)
    opening_start = offset + round(timeline["opening"][0] * FPS)
    opening_end = offset + round(timeline["opening"][1] * FPS)
    close_start = offset + round(timeline["readback"][0] * FPS)
    ranges = [
        (opening_start, opening_end, "crop=480:406:80:44,"),
        (offset, close_start, ""),
        (close_start, opening_start, "crop=480:406:80:44,"),
    ]
    opening_duration = round((opening_end - opening_start) * tempo) / FPS
    total_duration = round(sum(end - start for start, end, _ in ranges) * tempo) / FPS
    transcript_lines = ["# A cistern cleanout gasket in EasyCAD 4.50", ""]
    order = BEATS[-1:] + BEATS[:-1]

    with tempfile.TemporaryDirectory(dir=recorded) as temp:
        audio_path = Path(temp) / "voice.wav"
        with wave.open(str(audio_path), "wb") as audio:
            rate = 22050
            audio.setparams((1, 2, rate, 0, "NONE", "not compressed"))
            position = 0
            for item in order:
                time = VOICE_LEAD if item.name == "opening" else (
                    opening_duration + tempo * timeline[item.name][0] + VOICE_LEAD
                )
                start = round(rate * time)
                if position > start:
                    raise ValueError(f"Voice overlap starting at {item.name}")
                audio.writeframes(b"\0\0" * (start - position))
                with wave.open(str(recorded / "voice" / (item.name + ".wav"))) as voice:
                    assert (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) == (1, 2, rate)
                    count = voice.getnframes()
                    audio.writeframes(voice.readframes(count))
                position = start + count
                minute, seconds = divmod(int(time), 60)
                transcript_lines += [f"## {minute}:{seconds:02} {item.name.replace('_', ' ').title()}", "", item.text, ""]
            end = round(rate * total_duration)
            if end < position:
                raise ValueError("Last sentence goes past the picture")
            audio.writeframes(b"\0\0" * (end - position))

        norm = "loudnorm=I=-16.5:TP=-2:LRA=9"
        measure = ffmpeg("-i", audio_path, "-af", norm + ":print_format=json", "-f", "null", "-")
        values = json.loads(re.search(r"\{[^{}]+\}", measure.stderr).group())
        measured = ":".join(f"measured_{key}={values['input_' + key]}" for key in ("i", "tp", "lra", "thresh"))
        playlist = Path(temp) / "segments.txt"
        segments = []
        for i, (start, end, crop) in enumerate(ranges):
            segment = Path(temp) / f"segment-{i}.mp4"
            video_filter = (
                f"trim=start_frame={start}:end_frame={end},"
                f"setpts={tempo}*(PTS-STARTPTS),fps={FPS},{crop}"
                f"scale=-2:{HEIGHT}:flags=neighbor,"
                f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:0:black,setsar=1,format=yuv420p"
            )
            ffmpeg(
                "-y", "-threads", "2", "-i", recorded / "take.mkv", "-an",
                "-filter_threads", "3", "-vf", video_filter,
                "-c:v", "libx264", "-crf", 16, "-preset", "ultrafast", "-threads", 5,
                "-movie_timescale", "30000", "-video_track_timescale", "30000",
                segment,
            )
            segments.append(f"file '{segment.name}'")
            print(f"Rendered segment {i + 1} of {len(ranges)}", flush=True)
        playlist.write_text("\n".join(segments) + "\n")
        ffmpeg(
            "-y", "-f", "concat", "-safe", "0", "-i", playlist, "-i", audio_path,
            "-map", "0:v:0", "-map", "1:a:0",
            "-af", f"{norm}:{measured}:offset={values['target_offset']}:linear=true",
            "-c:v", "copy", "-c:a", "aac", "-ar", "48000", "-b:a", "128k",
            "-movflags", "+faststart", "-video_track_timescale", "30000", "-shortest", dest,
        )
    transcript.write_text("\n".join(transcript_lines))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recorded", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("transcript", type=Path)
    parser.add_argument("--tempo", type=float, default=1.0)
    args = parser.parse_args()
    build(args.recorded, args.destination, args.transcript, args.tempo)
