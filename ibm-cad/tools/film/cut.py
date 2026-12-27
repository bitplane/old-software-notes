#!/usr/bin/env python3
"""Cut the captured IBM CAD view, lay in the spoken cues and write the MP4."""

import argparse
from collections import OrderedDict
import json
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
WIDE = "scale=1440:1080:flags=neighbor:out_color_matrix=bt709,pad=1920:1080:240:0"
# x, y, width, height in the native 640 × 480 editor.
OVERVIEW = (4, 100, 520, 294)
DETAILS = {
    "08a": (5.1, (30, 53, 438, 378)),
    "08b": (4.25, (42, 59, 463, 358)),
    "09c": (11.7, OVERVIEW),
}
FFMPEG = ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-y"]


def run_ffmpeg(*arguments, **kwargs):
    return subprocess.run([*FFMPEG, *map(str, arguments)], check=True, **kwargs)


def read_capture(root, name):
    folder = root / name
    first_frame = json.loads((folder / f"{name}-capture.json").read_text())["first_frame"]
    moments = [json.loads(line) for line in (folder / f"{name}-cues.jsonl").read_text().splitlines()]
    return {
        current["id"]: (
            round((current["clock"] - first_frame) * FPS),
            round((following["clock"] - first_frame) * FPS),
            folder / f"{name}.mkv",
        )
        for current, following in zip(moments, moments[1:])
    }


def framing(crop):
    if crop is None:
        return WIDE + ",setsar=1"
    x, y, width, height = crop
    out_width = int(width * (1080 / height)) // 2 * 2
    return (
        f"crop={width}:{height}:{x}:{y},"
        f"scale={out_width}:1080:flags=neighbor:out_color_matrix=bt709,"
        f"pad=1920:1080:{(1920 - out_width) // 2}:0,setsar=1"
    )


def encode_clip(source, target, start, count, crop, final=False):
    video_filter = framing(crop)
    if final:
        video_filter += f",fade=t=out:st={count / FPS - 0.55:.5f}:d=0.5"
    run_ffmpeg(
        "-loglevel", "error", "-ss", f"{start / FPS:.8f}", "-i", source,
        "-vf", video_filter, "-frames:v", count, "-an", "-r", FPS,
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-threads", "3",
        "-g", "60", "-bf", "0", "-video_track_timescale", "15360",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709",
        "-color_trc", "bt709", "-color_primaries", "bt709", target,
    )
    actual = subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=nb_frames", "-of", "csv=p=0", target], text=True,
    ).strip()
    if int(actual) != count:
        raise RuntimeError(f"{target.name}: expected {count} frames, got {actual}")


def make_voice(lines, cue_starts, frames, wav_dir, output):
    sample_rate = 22050
    total_samples = round(frames * sample_rate / FPS)
    track = bytearray(total_samples * 2)
    previous_end = 0
    for _, ident, offset, _ in lines:
        with wave.open(str(wav_dir / f"{ident}-{offset}.wav")) as voice:
            if (voice.getframerate(), voice.getnchannels(), voice.getsampwidth()) != (sample_rate, 1, 2):
                raise ValueError(f"Unexpected WAV format in cue {ident}")
            start_frame, end_frame = cue_starts[ident]
            start = round((start_frame / FPS + float(offset)) * sample_rate)
            end = start + voice.getnframes()
            if start < previous_end or end > round(end_frame * sample_rate / FPS):
                raise ValueError(f"Speech crosses a timing boundary in cue {ident} at {offset} seconds")
            track[start * 2:end * 2] = voice.readframes(voice.getnframes())
            previous_end = end
    with wave.open(str(output), "wb") as mix:
        mix.setparams((1, 2, sample_rate, 0, "NONE", ""))
        mix.writeframes(track)


def normalization(mix):
    base = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-2:LRA=7"
    result = run_ffmpeg("-i", mix, "-af", base + ":print_format=json",
                        "-f", "null", "-", text=True, capture_output=True)
    measured = json.loads(re.findall(r"\{[^{}]+\}", result.stderr)[-1])
    names = {
        "measured_I": "input_i", "measured_TP": "input_tp", "measured_LRA": "input_lra",
        "measured_thresh": "input_thresh", "offset": "target_offset",
    }
    return base + ":" + ":".join(f"{key}={measured[value]}" for key, value in names.items()) + ":linear=true"


def mux(join_file, mix, metadata, frames, output):
    output_audio_rate = 48000
    samples = frames * output_audio_rate // FPS
    level = normalization(mix)
    audio_filter = f"{level},aresample={output_audio_rate},atrim=end_sample={samples},asetpts=N/SR/TB"
    run_ffmpeg(
        "-loglevel", "error", "-f", "concat", "-safe", "1", "-i", join_file,
        "-i", mix, "-f", "ffmetadata", "-i", metadata,
        "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "2",
        "-c:v", "copy", "-bsf:v", "setts=pts=N*512:dts=N*512:duration=512",
        "-video_track_timescale", "15360",
        "-af", audio_filter, "-c:a", "aac", "-b:a", "160k",
        "-ar", output_audio_rate, "-t", f"{frames / FPS:.8f}", "-movflags", "+faststart", output,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("script", type=Path)
    parser.add_argument("wavs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--scratch", type=Path, default=Path("cut"))
    options = parser.parse_args()
    folder = options.scratch
    folder.mkdir(exist_ok=True)
    options.output.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        row.split("|", 3) for row in options.script.read_text().splitlines()
        if row and not row.startswith("#")
    ]
    cue_chapters = OrderedDict((ident, chapter) for chapter, ident, _, _ in lines)
    sources = {**read_capture(options.capture, "preview"), **read_capture(options.capture, "layout"),
               **read_capture(options.capture, "details")}
    if list(sources) != list(cue_chapters):
        raise ValueError("Capture cue order differs from the narration.")

    clips = []
    timeline = ["Chapter\tCue\tStart (s)\tEnd (s)"]
    cue_starts = {}
    chapter_bounds = {}
    elapsed = 0
    for ident, chapter in cue_chapters.items():
        start, end, recording = sources[ident]
        count = end - start
        cue_starts[ident] = (elapsed, elapsed + count)
        chapter_start, _ = chapter_bounds.get(chapter, (elapsed, elapsed))
        chapter_bounds[chapter] = (chapter_start, elapsed + count)
        timeline.append(f"{chapter}\t{ident}\t{elapsed / FPS:.3f}\t{(elapsed + count) / FPS:.3f}")
        print(f"Cut {ident} at {elapsed / FPS:.2f}s ({count / FPS:.2f}s)", flush=True)
        if ident in DETAILS:
            change, detail_crop = DETAILS[ident]
            split = round(change * FPS)
            shots = [(start, split, None), (start + split, count - split, detail_crop)]
        else:
            shots = [(start, count, OVERVIEW if ident == "01a" else None)]
        for part, (first, frames, crop) in enumerate(shots):
            clip = folder / f"{ident}-{part}.mp4"
            encode_clip(recording, clip, first, frames, crop, ident == "09c" and part == 1)
            clips.append(clip)
        elapsed += count

    mix = folder / "voice.wav"
    make_voice(lines, cue_starts, elapsed, options.wavs, mix)
    metadata = folder / "chapters.txt"
    chapters = [";FFMETADATA1", "title=A boot jack in IBM CAD/3SX 3.0.1 (DOS, 1993)"]
    for chapter, (first, last) in chapter_bounds.items():
        chapters += ["[CHAPTER]", "TIMEBASE=1/30", f"START={first}", f"END={last}", f"title={chapter}"]
    metadata.write_text("\n".join(chapters) + "\n")
    join_file = folder / "concat.txt"
    join_file.write_text("".join(f"file '{clip.name}'\n" for clip in clips))
    mux(join_file, mix, metadata, elapsed, options.output)
    (options.output.parent / "timeline.tsv").write_text("\n".join(timeline) + "\n")


if __name__ == "__main__":
    main()
