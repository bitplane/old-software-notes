#!/usr/bin/env python3
"""Cut the timed window capture, align the WAVs, and mux the finished film."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import wave

from record import FPS, LEAD

# Source pixels. Text and graphics have different DOS video modes.
CROPS = {
    "menu": (720, 400, 0, 0),
    "sheet": (640, 480, 0, 0),
    "slot": (320, 228, 30, 121),
    "middle": (304, 190, 197, 137),
    "travel": (320, 180, 6, 296),
    "detail": (542, 370, 50, 42),
}
BASE = ["nice", "-n", "10", "ffmpeg", "-y", "-nostdin", "-hide_banner", "-loglevel", "error"]
ENCODE = ["-c:v", "libx264", "-preset", "veryfast", "-threads", "3", "-crf", "16",
          "-g", "60", "-bf", "0", "-pix_fmt", "yuv420p", "-r", str(FPS),
          "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"]
LOUDNESS = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"


def ff(*args, **kwargs):
    return subprocess.run([*BASE, *map(str, args)], timeout=120, check=True, **kwargs)


def filter_picture(framing):
    width, height, x, y = CROPS[framing]
    factor = min(1920 / width, 1080 / height)
    output_width = 2 * round(width * factor / 2)
    output_height = 2 * round(height * factor / 2)
    return (
        f"crop={width}:{height}:{x}:{y},"
        f"scale={output_width}:{output_height}:flags=neighbor:out_color_matrix=bt709,"
        "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,setsar=1"
    )


def duration(path):
    with wave.open(str(path)) as wav:
        return wav.getnframes() / wav.getframerate()


def scenes(work, pickup):
    cues = [
        {"cue": "01", "title": "Cold open", "framing": "sheet", "shot": "reopened"},
        {"cue": "02", "title": "Cold open detail", "framing": "detail", "shot": "detail"},
    ]
    recorded = {}
    for take in (work, pickup) if pickup else (work,):
        for line in (take / "capture.jsonl").read_text().splitlines():
            cue = json.loads(line)
            cue["source"] = take / "take.mkv"
            recorded[cue["cue"]] = cue
    # Allow X11 capture to settle at the beginning of the logon shot.
    recorded["03"]["start"] = max(recorded["03"]["start"], .20)
    cues.extend(recorded[cue] for cue in sorted(recorded))
    for cue in cues:
        wav = work / "wavs" / (cue["cue"] + ".wav")
        if "shot" in cue:
            seconds = duration(wav) + LEAD + .60
        else:
            seconds = round(cue["end"] * FPS) / FPS - round(cue["start"] * FPS) / FPS
        cue.update(frames=round(seconds * FPS), wav=wav)
    return cues


def voice(cues, wav_file):
    with wave.open(str(cues[0]["wav"]), "rb") as first:
        params = first.getparams()
    sample_width = params.sampwidth * params.nchannels
    lead = round(params.framerate * LEAD)
    total_frames = 0
    with wave.open(str(wav_file), "wb") as mixed:
        mixed.setparams(params)
        for cue in cues:
            start = round(total_frames * params.framerate / FPS)
            total_frames += cue["frames"]
            end = round(total_frames * params.framerate / FPS)
            with wave.open(str(cue["wav"]), "rb") as speech:
                count = speech.getnframes()
                audio = speech.readframes(count)
            tail = end - start - lead - count
            if tail < 0:
                raise ValueError(f"Narration overruns picture in cue {cue['cue']}")
            mixed.writeframesraw(bytes(lead * sample_width) + audio + bytes(tail * sample_width))


def normalize(mix):
    cmd = BASE + ["-loglevel", "info", "-i", str(mix), "-af", LOUDNESS + ":print_format=json",
                  "-f", "null", "-"]
    result = subprocess.run(cmd, check=True, text=True, capture_output=True, timeout=60)
    values = json.loads(re.findall(r"\{[^{}]+\}", result.stderr)[-1])
    keys = {"measured_I": "input_i", "measured_TP": "input_tp", "measured_LRA": "input_lra",
            "measured_thresh": "input_thresh", "offset": "target_offset"}
    measured = ":".join(f"{key}={values[name]}" for key, name in keys.items())
    return f"{LOUDNESS}:{measured}:linear=true"


def render(work, output, pickup):
    cues = scenes(work, pickup)
    shots = (pickup or work) / "shots"
    clips = work / "clips"
    clips.mkdir(exist_ok=True)
    elapsed = 0
    join = []
    timeline = ["cue\ttitle\tstart\tend\tcapture start\tcapture end\ttake"]
    for cue in cues:
        name = cue["cue"] + ".mp4"
        print(f"Cutting {name} {cue['title']}", flush=True)
        if "shot" in cue:
            source = ["-loop", "1", "-framerate", FPS, "-i", shots / (cue["shot"] + ".png")]
        else:
            start = round(cue["start"] * FPS) / FPS
            source = ["-ss", f"{start:.6f}", "-i", cue["source"]]
        ff(*source, "-filter_threads", "2", "-vf", filter_picture(cue["framing"]), "-an", *ENCODE,
           "-frames:v", cue["frames"], clips / name)
        end = elapsed + cue["frames"]
        take = "" if "shot" in cue else ("first" if cue["source"].parent == work else "second")
        timeline.append(f"{cue['cue']}\t{cue['title']}\t{elapsed / FPS:.3f}\t{end / FPS:.3f}"
                        f"\t{cue.get('start', '')}\t{cue.get('end', '')}\t{take}")
        join.append(f"file '{name}'")
        elapsed = end
    (work / "timeline.tsv").write_text("\n".join(timeline) + "\n")
    playlist = clips / "join.txt"
    playlist.write_text("\n".join(join) + "\n")
    mix = work / "voice.wav"
    voice(cues, mix)
    samples = elapsed * 48000 // FPS
    audio_filter = f"{normalize(mix)},aresample=48000,atrim=end_sample={samples},asetpts=N/SR/TB"
    ff("-f", "concat", "-safe", "1", "-i", playlist, "-i", mix, "-map", "0:v:0", "-map", "1:a:0",
       "-c:v", "copy", "-af", audio_filter, "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
       "-map_metadata", "-1", "-movflags", "+faststart", output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--pickup", type=Path, help="Use the replacement cues recorded in this take")
    args = parser.parse_args()
    render(args.work.resolve(), args.output.resolve(), args.pickup.resolve() if args.pickup else None)
