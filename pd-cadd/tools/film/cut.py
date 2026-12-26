#!/usr/bin/env python3
"""Cut the live run, align the narration, and embed captions and chapters."""
import argparse
import csv
import itertools
import json
from pathlib import Path
import re
import subprocess
import textwrap
import wave

FPS = 30
TITLE = "A nursery-pot carrier in PD CADD 2.1A (DOS, 1992)"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


def read_tsv(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def timestamp(seconds):
    minutes, ms = divmod(round(seconds * 1000), 60000)
    hours, minutes = divmod(minutes, 60)
    seconds, ms = divmod(ms, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{ms:03}"


def caption_chunks(text):
    lines = textwrap.wrap(text, width=39, break_long_words=False, break_on_hyphens=False)
    if len(lines) > 2 and len(lines[-1]) < 12:
        prefix, final_two = lines[:-2], " ".join(lines[-2:]).split()
        half = min(range(1, len(final_two)),
                   key=lambda n: abs(len(" ".join(final_two[:n])) - len(" ".join(final_two[n:]))))
        lines = prefix + [" ".join(final_two[:half]), " ".join(final_two[half:])]
    return ["\n".join(lines[n:n + 2]) for n in range(0, len(lines), 2)]


def arrange(directory, voice):
    timeline = {row["id"]: row for row in read_tsv(directory / "timing.tsv")}
    script = read_tsv(Path(__file__).with_name("script.tsv"))
    ranges = [("01a", "01b"), ("02a", "06e"), ("07a", "10c")]
    sections = []
    times = {}
    frame = 0
    for first, last in ranges:
        start = round(float(timeline[first]["start"]) * FPS)
        stop = round(float(timeline[last]["end"]) * FPS)
        shift = (frame - start) / FPS
        sections.append((start, stop))
        include = False
        for beat in script:
            cue = beat["id"]
            if cue == first:
                include = True
            if include:
                times[cue] = {field: float(timeline[cue][field]) + shift
                              for field in ["start", "end", "voice_start", "voice_end"]}
            if cue == last:
                include = False
        frame += stop - start

    captions = []
    chapters = [f";FFMETADATA1\ntitle={TITLE}"]
    sync = []
    total = frame / FPS
    sample_rate = 22050
    audio = bytearray(round(total * sample_rate) * 2)
    for beat in script:
        cue = beat["id"]
        start = times[cue]["voice_start"]
        end = times[cue]["voice_end"]
        chunks = caption_chunks(beat["narration"])
        weights = [len(chunk) for chunk in chunks]
        cursor = start
        for chunk, weight in zip(chunks, weights):
            next_time = cursor + (end - start) * weight / sum(weights)
            captions.append(f"{len(captions) + 1}\n{timestamp(cursor)} --> "
                            f"{timestamp(next_time)}\n{chunk}")
            cursor = next_time
        with wave.open(str(voice / f"{cue}.wav"), "rb") as sound:
            if (sound.getnchannels(), sound.getsampwidth(), sound.getframerate()) != (1, 2, sample_rate):
                raise ValueError(f"Unexpected audio format for {cue}")
            spoken = sound.readframes(sound.getnframes())
        offset = round(start * sample_rate) * 2
        if offset < 0 or offset + len(spoken) > len(audio):
            raise ValueError(f"Narration exceeds the film at {cue}")
        audio[offset:offset + len(spoken)] = spoken
        sync.append({"id": cue, "chapter": beat["chapter"], **times[cue]})

    for chapter, beats in itertools.groupby(script, key=lambda beat: beat["chapter"]):
        group = list(beats)
        start = max(0, round(times[group[0]["id"]]["start"] * 1000))
        end = round(times[group[-1]["id"]]["end"] * 1000)
        chapters.append(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={start}\nEND={end}\ntitle={chapter}")
    (directory / "captions.srt").write_text("\n\n".join(captions) + "\n", encoding="utf-8")
    (directory / "chapters.ffmeta").write_text("\n".join(chapters) + "\n", encoding="utf-8")
    (directory / "edit-timing.json").write_text(json.dumps(sync, indent=2) + "\n", encoding="utf-8")
    with wave.open(str(directory / "voice.wav"), "wb") as sound:
        sound.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
        sound.writeframes(audio)
    return sections, times


def loudness_filter(voice):
    settings = "loudnorm=I=-16.5:TP=-2.0:LRA=7"
    report = run("ffmpeg", "-hide_banner", "-nostats", "-i", str(voice),
                 "-af", f"{settings}:print_format=json", "-f", "null", "-",
                 capture_output=True, text=True).stderr
    measured = json.loads(re.findall(r"\{[^{}]+\}", report)[-1])
    names = {"I": "input_i", "TP": "input_tp", "LRA": "input_lra",
             "thresh": "input_thresh"}
    values = ":".join(f"measured_{name}={measured[field]}" for name, field in names.items())
    return f"{settings}:{values}:offset={measured['target_offset']}:linear=true"


def video_filter(sections, times):
    graph = ["[0:v]split=3[lead][build][finish]"]
    labels = ("lead", "build", "finish")
    for index, ((start, stop), label) in enumerate(zip(sections, labels)):
        graph.append(f"[{label}]trim=start_frame={start}:end_frame={stop},"
                     f"setpts=PTS-STARTPTS[v{index}]")
    graph.extend([
        "[v0][v1][v2]concat=n=3:v=1:a=0,split[wide][prompt]",
        "[wide]scale=1280:960:flags=neighbor,pad=1920:1080:320:60:black,setsar=1[wide_pad]",
        "[prompt]crop=276:49:0:408,scale=828:147:flags=neighbor,setsar=1[prompt_large]",
    ])
    windows = [
        (times["04b"]["start"] + 1.05, times["04c"]["start"] + 3.85),
        (times["05a"]["start"] + 4.05, times["05b"]["start"] + 2.05),
    ]
    clock = "+".join(f"between(t,{start:.3f},{end:.3f})" for start, end in windows)
    graph.append(f"[wide_pad]drawbox=x=320:y=877:w=1280:h=150:color=black:t=fill:"
                 f"enable='{clock}'[canvas]")
    graph.append(f"[canvas][prompt_large]overlay=x=320:y=877:enable='{clock}'[im]")
    title_end = times["01a"]["end"] + 1.1
    alpha = f"if(lt(t,0.5),min(1,t*2),max(0,min(1,({title_end:.3f}-t)*2)))"
    title = [
        (BOLD, "Nursery-pot", 48, 438, 38, "white"),
        (BOLD, "carrier", 48, 484, 38, "white"),
        (FONT, "PD CADD 2.1A", 48, 551, 23, "0x6ff6f5"),
        (FONT, "DOS, 1992", 48, 587, 23, "0xa9adaf"),
    ]
    captions = [f"drawtext=fontfile={font}:text='{label}':x={x}:y={y}:fontsize={size}:"
                f"fontcolor={color}:alpha='{alpha}'" for font, label, x, y, size, color in title]
    graph.append("[im]" + ",".join(captions) + ",format=yuv420p[out]")
    return ";\n".join(graph)


def cut(directory, voice, output):
    sections, times = arrange(directory, voice)
    audio = directory / "voice.wav"
    filters = directory / "filters.txt"
    filters.write_text(video_filter(sections, times), encoding="utf-8")
    run("ffmpeg", "-hide_banner", "-loglevel", "warning", "-stats", "-y",
        "-filter_complex_threads", "2",
        "-i", str(directory / "take.mkv"), "-i", str(audio),
        "-f", "srt", "-i", str(directory / "captions.srt"),
        "-f", "ffmetadata", "-i", str(directory / "chapters.ffmeta"),
        "-/filter_complex", str(filters), "-map", "[out]", "-map", "1:a", "-map", "2:s",
        "-map_metadata", "3", "-map_chapters", "3", "-metadata:s:s:0", "language=eng",
        "-metadata:s:a:0", "language=eng", "-disposition:s:0", "0",
        "-c:s", "mov_text", "-c:v", "libx264", "-preset", "fast", "-crf", "15",
        "-profile:v", "high", "-threads:v", "4", "-fps_mode", "cfr", "-r", "30",
        "-c:a", "aac", "-b:a", "144k", "-ar", "48000", "-af", loudness_filter(audio),
        "-movflags", "+faststart", str(output))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("voice", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cut(args.directory, args.voice, args.output)
