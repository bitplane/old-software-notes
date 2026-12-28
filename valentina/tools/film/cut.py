#!/usr/bin/env python3
"""Cut the recorded X11 picture, align the voice cues, and export the delivery MP4."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess as sp
import wave

FPS = 30
VOICE_RATE = 22050
WIDTH = 1920
HEIGHT = 1080
LOUDNESS = "I=-16.5:TP=-2.5:LRA=7"
FFMPEG = ("nice", "ffmpeg", "-hide_banner", "-nostdin", "-y")


def encode_shot(source, span, target):
    count = span["last"] - span["first"]
    filters = []
    if span["crop"]:
        x, y, w, h = span["crop"]
        filters.append(f"crop={w}:{h}:{x}:{y}")
    filters.append(f"scale={WIDTH}:{HEIGHT}:flags=lanczos")
    sp.run(
        [*FFMPEG, "-loglevel", "error", "-ss", f"{max(0, span['first'] - .4) / FPS:.6f}",
         "-threads", "2", "-i", source, "-an", "-filter_threads", "2",
         "-vf", ",".join(filters), "-frames:v", str(count), "-r", str(FPS),
         "-c:v", "libx264", "-preset", "fast", "-threads", "3", "-crf", "17",
         "-pix_fmt", "yuv420p", target], check=True,
    )
    result = sp.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=nb_frames", "-of", "csv=p=0", target], text=True,
    )
    if int(result.strip()) != count:
        raise RuntimeError(f"{span['label']} has {result.strip()} frames, expected {count}")


def make_voice(take, spans, cues, total, target):
    samples = round(total / FPS * VOICE_RATE)
    narration = bytearray(2 * samples)
    occupied = []
    for cue in cues:
        source_frame = round(cue["start"] * FPS)
        source = cue.get("source", "capture.mkv")
        span = next(s for s in spans
                    if s.get("source", "capture.mkv") == source and s["first"] <= source_frame < s["last"])
        output_frame = span["offset"] + source_frame - span["first"]
        start = round(output_frame / FPS * VOICE_RATE)
        with wave.open(str(take / "voice" / f"{cue['cue']}.wav"), "rb") as voice:
            assert (voice.getnchannels(), voice.getsampwidth(), voice.getframerate()) == (1, 2, VOICE_RATE)
            end = start + voice.getnframes()
            if end > samples or any(start < old_end and end > old_start for old_start, old_end in occupied):
                raise RuntimeError(f"Narration overlap or overrun at cue {cue['cue']}")
            occupied.append((start, end))
            narration[2 * start : 2 * end] = voice.readframes(voice.getnframes())
    with wave.open(str(target), "wb") as audio:
        audio.setparams((1, 2, VOICE_RATE, 0, "NONE", "not compressed"))
        audio.writeframes(narration)


def normalization(source):
    log = sp.run(
        [*FFMPEG, "-i", source, "-af", f"loudnorm={LOUDNESS}:print_format=json",
         "-f", "null", "-"], check=True, stderr=sp.PIPE, text=True,
    ).stderr
    values = json.loads(re.search(r"\{\s*\"input_i\".*?\}", log, re.S)[0])
    return (
        f"loudnorm={LOUDNESS}:measured_I={values['input_i']}:measured_TP={values['input_tp']}"
        f":measured_LRA={values['input_lra']}:measured_thresh={values['input_thresh']}"
        f":offset={values['target_offset']}:linear=true"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    take, output = args.take.resolve(), args.output.resolve()
    cut = json.loads((take / "cut.json").read_text())
    spans = cut["picture"]
    work = take / "edit"
    work.mkdir(exist_ok=True)
    total = 0
    targets = []
    for i, span in enumerate(spans):
        span["first"] = round(span["start"] * FPS)
        span["last"] = round(span["end"] * FPS)
        span["offset"] = total
        total += span["last"] - span["first"]
        targets.append(work / f"{i:02}.mp4")

    cue_sheet = work / "timeline.tsv"
    cue_sheet.write_text("start_seconds\tend_seconds\tshot\n" + "".join(
        f"{span['offset'] / FPS:.3f}\t"
        f"{(span['offset'] + span['last'] - span['first']) / FPS:.3f}\t"
        f"{span['label']}\n" for span in spans
    ))
    with ThreadPoolExecutor(max_workers=3) as pool:
        tasks = [pool.submit(encode_shot, take / span.get("source", "capture.mkv"), span, target)
                 for span, target in zip(spans, targets)]
        for task in tasks:
            task.result()
    video = work / "concat.txt"
    video.write_text("".join(
        f"file '{target.name}'\nduration {(span['last'] - span['first']) / FPS:.9f}\n"
        for span, target in zip(spans, targets)
    ))
    audio = work / "narration.wav"
    make_voice(take, spans, cut["voice"], total, audio)
    sp.run(
        [*FFMPEG, "-loglevel", "error", "-f", "concat", "-safe", "1", "-i", video,
         "-i", audio, "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
         "-af", normalization(audio), "-c:a", "aac", "-ar", "48000", "-b:a", "128k",
         "-movflags", "+faststart", output], check=True,
    )
    print(f"{len(spans)} shots, {len(cut['voice'])} narration cues, {total / FPS:.2f} s")


if __name__ == "__main__":
    main()
