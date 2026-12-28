"""Cut the live capture, align the workshop narration and render the master."""
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import wave

RATE = 22050
FPS = 30
CHAPTERS = {
    "00": "Why the cover splits",
    "01": "Start a drawing",
    "02": "Draw and mirror the first panel",
    "05": "Make the handhold and reuse it",
    "08": "Separate the two panels",
    "09": "Set up readable dimensions",
    "11": "Size the openings",
    "12": "Label and save the drawing",
    "13": "Export the handhold",
    "14": "Reopen the finished drawing",
}


def audio_track(takes, offsets, duration, path):
    audio = bytearray(round(duration * RATE) * 2)
    for cue in takes:
        offset = offsets[cue["cue"]]
        for beat in cue["beats"]:
            with wave.open(beat["wav"], "rb") as source:
                if (source.getframerate(), source.getnchannels(), source.getsampwidth()) != (RATE, 1, 2):
                    raise ValueError(f"Unexpected narration format in {beat['wav']}")
                pcm = source.readframes(source.getnframes())
            sample = round((beat["start"] + offset) * RATE) * 2
            audio[sample:sample + len(pcm)] = pcm
    with wave.open(str(path), "wb") as result:
        result.setparams((1, 2, RATE, len(audio) // 2, "NONE", "not compressed"))
        result.writeframes(audio)


def chapters(takes, offsets, duration, path):
    times = []
    for cue in takes:
        name = CHAPTERS.get(cue["cue"])
        if name:
            start = max(0, round(1000 * (cue["start"] + offsets[cue["cue"]])))
            times.append((start, name))
    times.sort()
    ends = [begin for begin, _ in times[1:]] + [round(duration * 1000)]
    metadata = [";FFMETADATA1", "title=A split trough cover in FelixCAD 5 LT Second Edition"]
    for (begin, name), end in zip(times, ends, strict=True):
        metadata.extend(["[CHAPTER]", "TIMEBASE=1/1000", f"START={begin}", f"END={end}", f"title={name}"])
    path.write_text("\n".join(metadata) + "\n")


def loudness_gain(path):
    result = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128",
        "-f", "null", "-"
    ], check=True, capture_output=True, text=True)
    measurement = re.findall(r"\bI:\s+(-?\d+\.\d+) LUFS", result.stderr)
    return -16.5 - float(measurement[-1])


def cut(take, reopen, output):
    build = [cue for cue in json.loads((take / "timeline.json").read_text())
             if "01" <= cue["cue"] <= "13"]
    ending = json.loads((reopen / "timeline.json").read_text())
    takes = build + ending
    cues = {cue["cue"]: cue for cue in takes}
    if set(cues) != {f"{index:02}" for index in range(15)}:
        raise ValueError("The capture is missing a cue")
    opening_start = math.ceil(cues["00"]["start"] * FPS)
    opening_end = math.floor(cues["00"]["end"] * FPS)
    main_start = math.ceil(cues["01"]["start"] * FPS)
    main_end = math.floor(cues["13"]["end"] * FPS)
    reopen_start = math.ceil(cues["14"]["start"] * FPS)
    reopen_end = math.floor(cues["14"]["end"] * FPS)

    opening_length = (opening_end - opening_start) / FPS
    build_length = (main_end - main_start) / FPS
    duration = opening_length + build_length + (reopen_end - reopen_start) / FPS
    offsets = {cue["cue"]: opening_length - main_start / FPS for cue in build}
    offsets["00"] = -opening_start / FPS
    offsets["14"] = opening_length + build_length - reopen_start / FPS

    wav = take / "aligned.wav"
    metadata = take / "chapters.ffmeta"
    audio_track(takes, offsets, duration, wav)
    chapters(takes, offsets, duration, metadata)
    gain = loudness_gain(wav)
    picture = (
        "[1:v]split[preview][reopened];"
        f"[preview]trim=start_frame={opening_start}:end_frame={opening_end},setpts=PTS-STARTPTS,"
        "crop=1024:576:172:137,scale=1920:1080:flags=lanczos,setsar=1[opening];"
        f"[0:v]trim=start_frame={main_start}:end_frame={main_end},setpts=PTS-STARTPTS,"
        "scale=1728:1080:flags=lanczos,pad=1920:1080:96:0,setsar=1[main];"
        f"[reopened]trim=start_frame={reopen_start}:end_frame={reopen_end},setpts=PTS-STARTPTS,"
        "scale=1728:1080:flags=lanczos,pad=1920:1080:96:0,setsar=1[closing];"
        "[opening][main][closing]concat=n=3:v=1:a=0[out]"
    )
    command = [
        "ffmpeg", "-hide_banner", "-nostats", "-n", "-i", str(take / "screen.mkv"),
        "-i", str(reopen / "screen.mkv"), "-i", str(wav), "-i", str(metadata), "-filter_complex_threads", "2",
        "-filter_complex", picture, "-map", "[out]", "-map", "2:a:0",
        "-map_metadata", "3", "-map_chapters", "3",
        "-c:v", "libx264", "-threads", "6", "-preset", "fast", "-crf", "16",
        "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-af", f"aresample=48000,volume={gain:.2f}dB,alimiter=limit=0.79:level=false:latency=true",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(output),
    ]
    subprocess.run(command, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("reopen", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cut(args.take, args.reopen, args.output)
