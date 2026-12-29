#!/usr/bin/env python3
"""Cut the time-marked live capture to narration, with readout and print close-ups."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import re
import subprocess
import wave

FPS = 30
SCRIPTS = Path(__file__).resolve().parent
CROPS = {
    "full": (0, 0, 640, 480),
    "block": (0, 61, 415, 370),
    "layout": (112, 74, 416, 332),
    "yard-settings": (126, 130, 388, 220),
    "yard-results": (127, 54, 386, 372),
    "template-settings": (157, 71, 328, 337),
    "quilt": (4, 66, 300, 366),
    # Ghostscript renders this page at 210 dpi.
    "proof-page": (12, 4, 1528, 1798),
    "proof-inset": (15, 0, 1100, 384),
    "proof-corner": (804, 307, 764, 482),
}
VOICE_OFFSET = {
    "01-rocker": 0.85,
    "02-intro": 0.43,
    "06-clockwise": 0.65,
    "14-repeat": 1.25,
    "18-blue-red": 1.45,
    "25-patch-proof": 0.40,
    "26-cutting-proof": 0.48,
    "28-finish": 0.50,
}
# Lead framing and cut point in seconds.
REFRAME = {
    "14-repeat": ("layout", 1.55),
    "18-blue-red": ("yard-settings", 0.94),
    "25-patch-proof": ("proof-page", 1.72),
}
FFMPEG = ["nice", "-n", "8", "ffmpeg", "-hide_banner", "-nostdin", "-v", "error", "-y"]
VIDEO = [
    "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15", "-threads", "3",
    "-pix_fmt", "yuv420p", "-g", "60", "-bf", "0", "-colorspace", "bt709",
    "-color_primaries", "bt709", "-color_trc", "bt709",
]


def run(*args, **kwargs):
    return subprocess.run([*FFMPEG, *map(str, args)], check=True, **kwargs)


def picture_filter(framing):
    x, y, w, h = CROPS[framing]
    factor = min(1080 / h, 1920 / w)
    width = 2 * round(w * factor / 2)
    height = 2 * round(h * factor / 2)
    scaling = "lanczos" if framing.startswith("proof") else "neighbor"
    return (
        f"crop={w}:{h}:{x}:{y},scale={width}:{height}:flags={scaling}:out_color_matrix=bt709,"
        f"pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x242628,setsar=1"
    )


def encode_scene(work, proof, row):
    ident, framing, start, frames, source = row
    dest = work / "clips" / (ident + ".mp4")
    outputs = ["-frames:v", frames, *VIDEO, dest]
    crop = picture_filter(framing)
    if start is None:
        inputs = ["-loop", "1", "-framerate", FPS, "-i", proof]
    else:
        inputs = ["-ss", f"{start:.6f}", "-i", source]
    if ident in REFRAME:
        first, cut_at = REFRAME[ident]
        split = round(cut_at * FPS)
        filtergraph = (
            f"[0:v]fps={FPS},split[wide][detail];"
            f"[wide]trim=end_frame={split},setpts=PTS-STARTPTS,{picture_filter(first)}[a];"
            f"[detail]trim=start_frame={split},setpts=PTS-STARTPTS,{crop}[b];"
            "[a][b]concat=n=2:v=1:a=0[v]"
        )
        run(*inputs, "-filter_complex_threads", "1",
            "-filter_complex", filtergraph, "-map", "[v]", *outputs)
    else:
        run(*inputs, "-filter_threads", "1",
            "-vf", f"fps={FPS},{crop}", *outputs)
    return dest


def mix_voice(work, timeline):
    def silence(samples):
        return bytes(samples * params.sampwidth * params.nchannels)

    with wave.open(str(work / "voice" / (timeline[0][0] + ".wav"))) as first:
        params = first.getparams()
    with wave.open(str(work / "narration.wav"), "wb") as mix:
        mix.setparams(params)
        previous = 0
        frames = 0
        for ident, _, _, count, _ in timeline:
            frames += count
            end = round(frames * params.framerate / FPS)
            offset = round(VOICE_OFFSET.get(ident, 0.32) * params.framerate)
            with wave.open(str(work / "voice" / (ident + ".wav"))) as voice:
                if voice.getparams()[:3] != params[:3]:
                    raise ValueError(f"Incompatible source audio for {ident}")
                length = voice.getnframes()
                content = voice.readframes(length)
            tail = end - previous - offset - length
            if tail < 0:
                raise ValueError(f"Narration overruns {ident} by {-tail / params.framerate:.2f}s")
            mix.writeframesraw(silence(offset) + content + silence(tail))
            previous = end


def loudness_filter(voice):
    base = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.7:LRA=6"
    report = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(voice),
         "-af", base + ":print_format=json", "-f", "null", "-"],
        check=True, text=True, capture_output=True,
    )
    stats = json.loads(re.findall(r"\{[^{}]+\}", report.stderr)[-1])
    keys = {
        "measured_I": "input_i", "measured_LRA": "input_lra", "measured_TP": "input_tp",
        "measured_thresh": "input_thresh", "offset": "target_offset",
    }
    measurements = ":".join(f"{key}={stats[value]}" for key, value in keys.items())
    return base + ":" + measurements + ":linear=true"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("proof", type=Path, help="210 dpi raster of the cut template from this take")
    parser.add_argument("movie", type=Path)
    parser.add_argument("--pickup", type=Path, action="append", default=[],
                        help="An additional capture folder containing a continuation")
    args = parser.parse_args()
    work = args.work.resolve()
    (work / "clips").mkdir(exist_ok=True)
    marks = {}
    for directory in [work, *map(Path.resolve, args.pickup)]:
        epoch = float(re.search(r"start: (\d+\.\d+)", (directory / "capture.log").read_text())[1])
        for row in json.loads((directory / "marks.json").read_text()):
            marks[row["id"]] = (row["start"] - epoch, row["end"] - row["start"],
                                str(directory / "capture.mkv"))
    timeline = []
    with (SCRIPTS / "script.tsv").open() as file:
        for cue in csv.DictReader(file, delimiter="\t"):
            ident, framing = cue["id"], cue["framing"]
            if framing.startswith("proof"):
                start, duration, source = None, float(cue["seconds"]), None
            else:
                start, duration, source = marks[ident]
            timeline.append((ident, framing, start, round(FPS * duration), source))
    (work / "edit.json").write_text(json.dumps(timeline, indent=2) + "\n")
    mix_voice(work, timeline)

    with ThreadPoolExecutor(max_workers=2) as workers:
        clips = list(workers.map(lambda row: encode_scene(work, args.proof, row), timeline))
    concat = work / "concat.txt"
    concat.write_text("".join(f"file clips/{path.name}\n" for path in clips))
    voice = work / "narration.wav"
    run("-f", "concat", "-safe", "1", "-i", concat, "-i", voice,
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
        "-bsf:v", "setts=pts=N/(30*TB):dts=N/(30*TB):duration=1/(30*TB)",
        "-af", loudness_filter(voice),
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
        "-map_metadata", "-1", args.movie)


if __name__ == "__main__":
    main()
