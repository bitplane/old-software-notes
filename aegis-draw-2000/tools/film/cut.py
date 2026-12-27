#!/usr/bin/env python3
"""Cut the two takes and place the narration at the recorded cue times."""
import argparse
from array import array
import json
from pathlib import Path
import subprocess
import wave

from record import CHAPTERS, PICKUPS, ZOOMS, ffmpeg


FPS = 30


def run(*args):
    subprocess.run(ffmpeg("-nostdin", "-y", *args), check=True)


def clock(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes}:{seconds:02}"


def write_audio(path, pairs, duration):
    rate = 22050
    samples = array("h", [0]) * round(duration * rate)
    previous_end = 0
    for offset, folder, cue in pairs:
        with wave.open(str(folder / "voice" / cue["file"])) as source:
            if (source.getnchannels(), source.getsampwidth(), source.getframerate()) != (1, 2, rate):
                raise ValueError(f"Unexpected voice sample format: {cue['file']}")
            start = round((offset + cue["time"]) * rate)
            end = start + source.getnframes()
            if start < previous_end or end > len(samples):
                raise ValueError(f"Voice cue would be clipped or overlap: {cue['text']}")
            samples[start:end] = array("h", source.readframes(source.getnframes()))
            previous_end = end
    with wave.open(str(path), "wb") as target:
        target.setparams((1, 2, rate, len(samples), "NONE", "not compressed"))
        target.writeframes(samples.tobytes())


def encode_view(folder, view, start_frame, count, output):
    x, y, width, height = ZOOMS[view]
    fit = (f"crop={width}:{height}:{x}:{y},"
           "eq=gamma=1.35,"
           "scale=1920:1080:force_original_aspect_ratio=decrease:"
           "force_divisible_by=2:flags=neighbor,"
           "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x101010,setsar=1")
    run("-ss", f"{start_frame / FPS:.8f}", "-threads", 2, "-i", folder / "capture.mkv",
        "-an", "-filter_threads", 2, "-vf", fit, "-r", FPS, "-frames:v", count,
        "-c:v", "libx264", "-threads", 4, "-preset", "fast", "-crf", 16,
        "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-colorspace", "bt709", output)
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
        "-of", "csv=p=0", str(output)
    ], text=True).strip()
    if int(probe) != count:
        raise ValueError(f"{output}: expected {count} frames, read {probe}")


def mux(cut, output):
    audio = cut / "narration.wav"
    with wave.open(str(audio)) as source:
        output_samples = round(source.getnframes() * 48000 / source.getframerate())
    pre = "aresample=48000,alimiter=limit=0.58:attack=4:release=65:level=false:latency=true,"
    target = "loudnorm=I=-16.5:TP=-3.5:LRA=8"
    analysis = subprocess.run([
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(audio), "-af",
        pre + target + ":print_format=json", "-f", "null", "-"
    ], capture_output=True, text=True, check=True).stderr
    start, end = analysis.rfind("{"), analysis.rfind("}") + 1
    measurements = json.loads(analysis[start:end])
    values = [f"measured_{key}={measurements[f'input_{key}']}" for key in ("i", "tp", "lra", "thresh")]
    normalize = ":".join([target, *values, f"offset={measurements['target_offset']}"])
    run("-f", "concat", "-safe", 1, "-i", cut / "pieces.txt", "-i", audio,
        "-f", "ffmetadata", "-i", cut / "chapters.txt", "-map", "0:v", "-map", "1:a",
        "-map_metadata", 2, "-map_chapters", 2, "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        "-af", pre + normalize + f",aresample=48000,atrim=end_sample={output_samples},asetpts=N/SR/TB",
        "-movflags", "+faststart", output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path, help="Private workspace containing takes/drawing and takes/opening")
    parser.add_argument("output", type=Path, help="Directory to receive the film and the timed script")
    args = parser.parse_args()
    cut = args.work / "cut"
    cut.mkdir(parents=True, exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)

    total_frames = 0
    pieces = []
    pairs = []
    chapters = []
    last_chapter = None
    script = ["# Narration for A maple sap bucket lid in Aegis DRAW 2000", ""]
    for name in ("opening", "drawing"):
        folder = args.work / "takes" / name
        data = json.loads((folder / "timeline.json").read_text())
        offset = total_frames / FPS
        views = data["clips"]
        end_frame = round((data["end"] - 0.15) * FPS)
        first_frame = round(views[0]["time"] * FPS)
        for index, view in enumerate(views):
            start = round(view["time"] * FPS)
            stop = round(views[index + 1]["time"] * FPS) if index + 1 < len(views) else end_frame
            output = cut / f"piece-{len(pieces):02}.mp4"
            print(f"{name} {view['view']}: {(stop-start)/FPS:.1f}s", flush=True)
            encode_view(folder, view["view"], start, stop - start, output)
            pieces.append(output.name)
        for cue in data["cues"]:
            origin = offset - first_frame / FPS
            pairs.append((origin, folder, cue))
            when = origin + cue["time"]
            if last_chapter != cue["chapter"]:
                last_chapter = cue["chapter"]
                chapters.append((int((when - 0.3) * 1000), CHAPTERS[last_chapter]))
                script.extend([f"## {CHAPTERS[last_chapter]}", ""])
            script.extend([f"**{clock(when)}** {cue['text']}", ""])
            if cue["text"] in PICKUPS:
                delay, filename, text = PICKUPS[cue["text"]]
                pairs.append((origin, folder, {"time": cue["time"] + delay, "file": filename, "text": text}))
                script.extend([f"**{clock(when + delay)}** {text}", ""])
        total_frames += end_frame - first_frame

    duration = total_frames / FPS
    metadata = [";FFMETADATA1", "title=A maple sap bucket lid in Aegis DRAW 2000 1.00"]
    chapters[0] = (0, chapters[0][1])
    for index, (start, title) in enumerate(chapters):
        end = chapters[index + 1][0] if index + 1 < len(chapters) else round(duration * 1000)
        metadata.extend(["[CHAPTER]", "TIMEBASE=1/1000", f"START={start}", f"END={end}", f"title={title}"])
    (cut / "chapters.txt").write_text("\n".join(metadata) + "\n")
    (cut / "pieces.txt").write_text("".join(f"file '{name}'\n" for name in pieces))
    write_audio(cut / "narration.wav", pairs, duration)
    mux(cut, args.output / "aegis-draw-2000.mp4")
    (args.output / "script.md").write_text("\n".join(script))


if __name__ == "__main__":
    main()
