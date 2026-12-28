#!/usr/bin/env python3
"""Cut the live take to its narration and render a 1080p tutorial."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import wave

from timing import beats

FPS = 30
VOICE_START = 0.20
FULL_SCREEN = (0, 0, 800, 574)
# A detail can continue across a beat when no control outside it is used.
DETAIL_FROM_START = {24, 36}
NUMBER = r"[-+\d.]+"


def run(*command, **kwargs):
    return subprocess.run(command, check=True, **kwargs)


def fit_picture(crop):
    x, y, width, height = crop
    return (
        f"crop={width}:{height}:{x}:{y}:exact=1,"
        "scale=1920:1080:force_original_aspect_ratio=decrease:"
        "force_divisible_by=2:flags=lanczos:out_color_matrix=bt709,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p"
    )


def cut_beat(index, beat, mark, source, first_packet, rendered, reuse):
    start = mark["start"] - first_packet
    frames = round((mark["end"] - mark["start"]) * FPS)
    held = round((mark["action_end"] - mark["start"] + 0.18) * FPS)
    if index in DETAIL_FROM_START:
        held = 0

    filters = "fps=30:start_time=0,tpad=stop_mode=clone:stop_duration=0.2,setsar=1"
    destination = rendered / f"{index:02}.mp4"
    if reuse and destination.is_file():
        count = subprocess.check_output([
            "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
            "stream=nb_frames", "-of", "csv=p=0", destination,
        ], text=True).strip()
        if count == str(frames):
            return frames
    if beat.closeup and held <= 0:
        video_filter = filters + "," + fit_picture(beat.closeup)
        setup = ["-vf", video_filter]
    elif beat.closeup and frames - held >= 36:
        graph = (
            f"[0:v]{filters},split[wide][detail];"
            f"[wide]trim=end_frame={held},setpts=PTS-STARTPTS,{fit_picture(FULL_SCREEN)}[a];"
            f"[detail]trim=start_frame={held}:end_frame={frames},"
            f"setpts=PTS-STARTPTS,{fit_picture(beat.closeup)}[b];"
            "[a][b]concat=n=2:v=1:a=0,setsar=1[out]"
        )
        setup = ["-filter_complex", graph, "-map", "[out]"]
    else:
        setup = ["-vf", filters + "," + fit_picture(FULL_SCREEN)]

    print(f"Cut {index:02} {beat.section}: {frames / FPS:.2f}s", flush=True)
    run(
        "ffmpeg", "-hide_banner", "-nostdin", "-v", "error", "-y",
        "-filter_threads", "2", "-filter_complex_threads", "2",
        "-ss", f"{start:.6f}", "-threads", "2", "-i", source,
        *setup, "-frames:v", str(frames), "-an", "-c:v", "libx264",
        "-threads", "3", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-video_track_timescale", "30000", destination,
    )
    return frames


def make_sound(take, rendered, frame_counts):
    voice_rate = 22050
    source = rendered / "narration.wav"
    elapsed = 0
    with wave.open(str(source), "wb") as track:
        track.setparams((1, 2, voice_rate, 0, "NONE", "not compressed"))
        for index, frames in enumerate(frame_counts):
            with wave.open(str(take / "voice" / f"{index:02}.wav")) as reader:
                assert (reader.getnchannels(), reader.getsampwidth(), reader.getframerate()) == (1, 2, voice_rate)
                samples = reader.readframes(reader.getnframes())
            offset = round(VOICE_START * voice_rate)
            length = round((elapsed + frames) * voice_rate / FPS) - round(elapsed * voice_rate / FPS)
            tail = length - offset - len(samples) // 2
            if tail < 0:
                raise ValueError(f"Voice beat {index} outlasts its picture.")
            track.writeframesraw(bytes(offset * 2) + samples + bytes(tail * 2))
            elapsed += frames

    norm = "loudnorm=I=-16.5:TP=-2.5:LRA=7"
    measurement = run(
        "ffmpeg", "-hide_banner", "-nostdin", "-i", source, "-af",
        norm + ":print_format=json", "-f", "null", "-", capture_output=True, text=True,
    )
    measured = json.loads(re.search(r'\{[^{}]+\}', measurement.stderr, re.S)[0])
    for key in ("I", "TP", "LRA", "thresh"):
        value = measured[f"input_{key.lower()}"]
        if not re.fullmatch(NUMBER, value):
            raise ValueError(f"Could not measure narration {key}: {value}")
        norm += f":measured_{key}={value}"
    norm += f":offset={measured['target_offset']}:linear=true"
    normalized = rendered / "narration.m4a"
    run(
        "ffmpeg", "-hide_banner", "-nostdin", "-v", "error", "-y", "-i", source,
        "-af", norm, "-ar", "48000", "-c:a", "aac", "-b:a", "128k", normalized,
    )
    return normalized


def chapters(rendered, sequence, frame_counts):
    path = rendered / "chapters.txt"
    headings = []
    elapsed = 0
    for beat, frames in zip(sequence, frame_counts, strict=True):
        if not headings or headings[-1][0] != beat.section:
            headings.append((beat.section, elapsed))
        elapsed += frames
    contents = [";FFMETADATA1", "title=A mason’s line winder in JustCAD 4.00 (Windows 95, 2001)"]
    ends = [frame for _, frame in headings[1:]] + [elapsed]
    for (title, start), end in zip(headings, ends, strict=True):
        contents.extend(("[CHAPTER]", f"TIMEBASE=1/{FPS}", f"START={start}", f"END={end}", f"title={title}"))
    path.write_text("\n".join(contents) + "\n")
    return path


def take_sources(directory):
    marks = json.loads((directory / "timings.json").read_text())
    recovered = directory / "recovered.mkv"
    source = recovered if recovered.exists() else directory / "take.mkv"
    first_packet = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=start_time",
        "-of", "csv=p=0", source,
    ], text=True).strip())
    return {int(index): (mark, source, first_packet) for index, mark in marks.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--pickup", type=Path, help="use these replacement source cues where supplied")
    parser.add_argument("--partial", action="store_true", help="render only available cues")
    parser.add_argument("--reuse", action="store_true", help="reuse previously rendered cues")
    args = parser.parse_args()
    take = args.take.resolve()
    rendered = take / "render"
    rendered.mkdir(exist_ok=True)
    sequence = beats()
    sources = take_sources(take)
    if args.pickup:
        sources.update(take_sources(args.pickup.resolve()))
    if not args.partial and len(sources) != len(sequence):
        raise RuntimeError("Some narration cues lack footage.")
    with ThreadPoolExecutor(max_workers=3) as workers:
        jobs = [
            workers.submit(cut_beat, index, sequence[index], *sources[index], rendered, args.reuse)
            for index in sorted(sources)
        ]
        frames = [job.result() for job in jobs]
    if args.partial:
        return
    audio = make_sound(take, rendered, frames)
    chapter_metadata = chapters(rendered, sequence, frames)
    listing = rendered / "concat.txt"
    listing.write_text("".join(f"file '{index:02}.mp4'\n" for index in range(len(sequence))))
    run(
        "ffmpeg", "-hide_banner", "-nostdin", "-v", "error", "-y",
        "-f", "concat", "-safe", "0", "-i", listing, "-i", audio,
        "-f", "ffmetadata", "-i", chapter_metadata, "-map", "0:v", "-map", "1:a",
        "-map_metadata", "2", "-map_chapters", "2", "-c", "copy",
        "-movflags", "+faststart", args.output,
    )


if __name__ == "__main__":
    main()
