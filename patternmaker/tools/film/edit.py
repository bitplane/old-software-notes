#!/usr/bin/env python3
"""Cut timed PatternMaker captures and mix the workshop narration."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess as sp
import textwrap
import wave

FPS = 30
RATE = 22050
LOUDNESS = "loudnorm=I=-16.5:TP=-1.5:LRA=7"


def ffmpeg(*args, capture=False):
    cmd = ["ffmpeg", "-hide_banner", "-nostdin", "-y"]
    if not capture:
        cmd.extend(["-loglevel", "error"])
    return sp.run([*cmd, *map(str, args)], check=True, text=True, capture_output=capture)


def frame_crop(crop):
    x, y, width, height = crop
    return ",".join([
        f"crop={width}:{height}:{x}:{y}",
        "scale=1920:1080:flags=lanczos:out_color_matrix=bt709",
        "setsar=1", "format=yuv420p",
    ])


def cut(take, scene, settings):
    name = scene["name"]
    source = take / "source" / f"{name}.mkv"
    cut_path = take / "cuts" / f"{name}.mp4"
    start = scene["lead_frames"]
    end = start + scene["frames"]
    filters = [f"trim=start_frame={start}:end_frame={end}", "setpts=PTS-STARTPTS"]
    if name == "15-save-menu":
        left, top, w, h, first, color = settings["menu_history_mask"]
        # The menu paints one black frame before displaying its contents.
        filters += ["settb=1/30", "setpts=N", f"select='not(eq(n,{first - 1}))'", "fps=30"]
        filters.append(
            f"drawbox=x={left}:y={top}:w={w}:h={h}:color={color}:t=fill:"
            f"enable='gte(n,{first})'"
        )
    reframe = settings["wide_after_frame"].get(name)
    if reframe is not None:
        filters.append("split[left][right]")
        initial = frame_crop(scene["crop"])
        wide = frame_crop((4, 30, 1216, 684))
        graph = ";".join([
            f"[0:v]{','.join(filters)}",
            f"[left]trim=end_frame={reframe},setpts=PTS-STARTPTS,{initial}[detail]",
            f"[right]trim=start_frame={reframe},setpts=PTS-STARTPTS,{wide}[wide]",
            "[detail][wide]concat=n=2:v=1:a=0,settb=1/30,setpts=N[picture]",
        ])
        video_filters = ["-filter_complex_threads", "2", "-filter_complex", graph,
                         "-map", "[picture]"]
    else:
        filters += [frame_crop(scene["crop"]), "settb=1/30", "setpts=N"]
        video_filters = ["-filter_threads", "2", "-vf", ",".join(filters)]
    ffmpeg("-i", source, *video_filters,
           "-an", "-c:v", "libx264", "-preset", "fast", "-tune", "stillimage",
           "-threads", "4", "-crf", "16", "-r", FPS, "-fps_mode", "cfr",
           "-color_range", "tv", "-colorspace", "bt709",
           "-color_primaries", "bt709", "-color_trc", "bt709", cut_path)
    return cut_path


def srt_time(seconds):
    millis = round(seconds * 1000)
    minutes, millis = divmod(millis, 60000)
    hours, minutes = divmod(minutes, 60)
    second, millis = divmod(millis, 1000)
    return f"{hours:02}:{minutes:02}:{second:02},{millis:03}"


def add_caption(lines, sentence, start, duration):
    text = sentence.replace("O K", "OK")
    text = text.replace("seven point five", "7.5").replace("two thousand sixteen", "2016")
    wrapped = textwrap.wrap(text, width=45, break_long_words=False)
    groups = [wrapped[i:i+2] for i in range(0, len(wrapped), 2)]
    elapsed = 0
    for group in groups:
        length = duration * sum(map(len, group)) / sum(map(len, wrapped))
        lines.append("\n".join([
            str(len(lines) + 1),
            f"{srt_time(start + elapsed)} --> {srt_time(start + elapsed + length)}",
            *group,
        ]))
        elapsed += length


def mix(take, scenes):
    total_frames = 0
    captions = []
    voice_path = take / "voice.wav"
    pcm = bytearray()
    for scene in scenes:
        for entry in scene["speech"]:
            at = total_frames / FPS + entry["start"]
            with wave.open(str(take / "voice" / (entry["cue"] + ".wav"))) as voice:
                if (voice.getframerate(), voice.getnchannels(), voice.getsampwidth()) != (RATE, 1, 2):
                    raise ValueError("Expected mono 16-bit 22050 Hz narration")
                start = round(at * RATE) * 2
                if start < len(pcm):
                    raise ValueError(f"Overlapping narration around cue {entry['cue']}")
                pcm.extend(bytes(start - len(pcm)))
                pcm.extend(voice.readframes(voice.getnframes()))
            add_caption(captions, entry["text"], at, entry["duration"])
        total_frames += scene["frames"]
    frames = total_frames * RATE // FPS
    pcm.extend(bytes(frames * 2 - len(pcm)))
    with wave.open(str(voice_path), "wb") as wav:
        wav.setparams((1, 2, RATE, frames, "NONE", "not compressed"))
        wav.writeframes(pcm)
    subtitle_path = take / "captions.srt"
    subtitle_path.write_text("\n\n".join(captions) + "\n")
    return voice_path


def measure_voice(voice):
    stats = ffmpeg("-i", voice, "-af", f"highpass=f=65,{LOUDNESS}:print_format=json",
                   "-f", "null", "-", capture=True)
    data = json.loads(re.findall(r"\{[^{}]+\}", stats.stderr)[-1])
    settings = ":".join(f"measured_{key}={data['input_' + key]}"
                        for key in ["i", "tp", "lra", "thresh"])
    return f"highpass=f=65,{LOUDNESS}:{settings}:offset={data['target_offset']}:linear=true"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("take", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--settings", type=Path, default=Path(__file__).with_name("edit.json"))
    args = parser.parse_args()
    take = args.take.resolve()
    settings = json.loads(args.settings.read_text())
    scenes = [json.loads(path.read_text()) for path in sorted((take / "source").glob("*.json"))]
    if len(scenes) != 16:
        parser.error(f"Expected 16 shot manifests, found {len(scenes)}")
    (take / "cuts").mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=2) as threads:
        jobs = [threads.submit(cut, take, scene, settings) for scene in scenes]
        voice = mix(take, scenes)
        voice_filter = measure_voice(voice)
        cuts = [job.result() for job in jobs]
    # A relative path keeps the concat manifest valid when a take moves.
    files = take / "cuts" / "order.txt"
    files.write_text("".join(f"file '{cut_path.name}'\n" for cut_path in cuts))
    ffmpeg("-f", "concat", "-safe", "1", "-i", files, "-i", voice,
           "-map", "0:v:0", "-map", "1:a:0",
           "-c:v", "copy", "-af", voice_filter, "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
           "-movflags", "+faststart", args.output)
    print(args.output)


if __name__ == "__main__":
    main()
