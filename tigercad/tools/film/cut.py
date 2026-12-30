#!/usr/bin/env python3
"""Cut the live desktop capture to the narration and level the final mix."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import sys
import wave

FILM = Path(__file__).resolve().parents[1]
FPS = 30
LEAD = .15
USE_DIALOG_VIEW = {"origin", "hole", "native", "export"}
DETAILS = {
    "arc_last": (3.1, [256, 113, 448, 252]),
    "width_place": (3.1, [200, 220, 560, 315]),
    "height": (1.65, [358, 112, 592, 333]),
    "opening": (2.2, [270, 81, 416, 234]),
    "radius": (2.0, [359, 194, 288, 162]),
    "diameter": (1.9, [65, 105, 416, 234]),
    "pitch": (2.0, [283, 240, 400, 225]),
}
FF = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y"]
PICTURE = [
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-threads", "2",
    "-g", "60", "-bf", "0", "-pix_fmt", "yuv420p", "-r", str(FPS), "-an",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
]


def ff(*args, **kwargs):
    return subprocess.run([*FF, *map(str, args)], check=True, **kwargs)


def framing(crop):
    prefix = ""
    if crop:
        x, y, w, h = crop
        prefix = f"crop={w}:{h}:{x}:{y},"
    return prefix + "scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1"


def render_scene(work, cue, marks, seconds, sources=None, reuse=False):
    frames = round(seconds * FPS)
    path = work / "clips" / f"{cue}.mp4"
    if reuse and path.exists():
        previous = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", str(path)],
            capture_output=True, text=True,
        )
        if previous.returncode == 0 and previous.stdout.strip() == str(frames):
            return path
    if cue == "preview":
        ff("-filter_threads", "2", "-loop", "1", "-framerate", FPS, "-i", work / "finish.png",
           "-vf", framing([99, 70, 800, 450]), "-frames:v", frames, *PICTURE, path)
        return path
    start, end, changes = marks[cue]
    source = sources[cue] if sources else work / "screen.mkv"
    if cue == "finish":
        # Use a finite live clip and a separate hold of the clean drawing.
        split = round(7.8 * FPS)
        live = path.with_name("finish-live.mp4")
        hold = path.with_name("finish-hold.mp4")
        ff("-filter_threads", "2", "-ss", f"{start:.5f}", "-i", source, "-vf", framing(None),
           "-frames:v", split, *PICTURE, live)
        ff("-filter_threads", "2", "-loop", "1", "-framerate", FPS, "-i", work / "finish.png",
           "-vf", framing([99, 70, 800, 450]), "-frames:v", frames - split, *PICTURE, hold)
        sequence = path.with_name("finish-join.txt")
        sequence.write_text(f"file '{live.name}'\nfile '{hold.name}'\n")
        ff("-f", "concat", "-safe", "1", "-i", sequence, "-c", "copy", path)
        return path
    views = [(0, None)]
    if cue in USE_DIALOG_VIEW:
        views.extend((round(t * FPS), crop) for t, crop in changes)
    elif cue in DETAILS:
        hold, crop = DETAILS[cue]
        views.append((frames - round(hold * FPS), crop))
    # Skip cuts that would leave a crop on screen for less than a second.
    views = [(t, crop) for i, (t, crop) in enumerate(views)
             if i == 0 or (views[i + 1][0] if i + 1 < len(views) else frames) - t >= FPS]
    views = [(t, crop) for i, (t, crop) in enumerate(views)
             if i == 0 or crop != views[i - 1][1]]
    base = f"fps={FPS},tpad=stop_mode=clone:stop_duration=0.25"
    if len(views) == 1:
        filters = ["-vf", base + "," + framing(views[0][1])]
    else:
        labels = "".join(f"[v{i}]" for i in range(len(views)))
        graph = [f"[0:v]{base},split={len(views)}{labels}"]
        for i, (t, crop) in enumerate(views):
            stop = views[i + 1][0] if i + 1 < len(views) else frames
            if cue == "width_place" and crop:
                still = round(8.55 * FPS)
                timing = (f"trim=start_frame={still}:end_frame={still+1},setpts=PTS-STARTPTS,"
                          f"tpad=stop_mode=clone:stop_duration={(stop-t)/FPS:.5f},"
                          f"trim=end_frame={stop-t}")
            else:
                timing = f"trim=start_frame={t}:end_frame={stop},setpts=PTS-STARTPTS"
            graph.append(f"[v{i}]{timing},{framing(crop)}[s{i}]")
        clips = "".join(f"[s{i}]" for i in range(len(views)))
        filters = ["-filter_complex", ";".join(
            [*graph, f"{clips}concat=n={len(views)}:v=1:a=0[out]"]), "-map", "[out]"]
    ff("-filter_threads", "2", "-filter_complex_threads", "2",
       "-ss", f"{start:.5f}", "-t", f"{end-start:.5f}", "-i", source,
       *filters, "-frames:v", frames, *PICTURE, path)
    return path


def make_voice(work, scenes):
    dest = work / "mix.wav"
    with wave.open(str(work / "voice/preview.wav")) as sample:
        params = sample.getparams()

    def silence(count):
        return bytes(count * params.nchannels * params.sampwidth)

    elapsed = 0
    with wave.open(str(dest), "wb") as mix:
        mix.setparams(params)
        for cue, seconds in scenes:
            start = round(elapsed * params.framerate / FPS)
            elapsed += round(FPS * seconds)
            end = round(elapsed * params.framerate / FPS)
            with wave.open(str(work / "voice" / f"{cue}.wav")) as part:
                if part.getparams()[:3] != params[:3]:
                    raise RuntimeError(f"Inconsistent voice format for {cue}")
                length = part.getnframes()
                pcm = part.readframes(length)
            lead = round(LEAD * params.framerate)
            mix.writeframesraw(silence(lead) + pcm + silence(end - start - lead - length))
    return dest


def loudness(audio):
    base = "pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6"
    result = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", str(audio),
         "-af", base + ":print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    readings = json.loads(re.findall(r"\{[^{}]+\}", result.stderr)[-1])
    fields = ("I", "LRA", "TP", "thresh")
    measured = ":".join(f"measured_{k}={readings['input_' + k.lower()]}" for k in fields)
    return f"{base}:{measured}:offset={readings['target_offset']}:linear=true"


def main():
    work = Path(sys.argv[1]).resolve()
    output = Path(sys.argv[2]).resolve()
    reuse = "--reuse" in sys.argv[3:]
    marks = {}
    sources = {}
    for path in sorted(work.glob("take*.json")):
        part = json.loads(path.read_text())
        suffix = path.stem.removeprefix("take")
        marks.update(part)
        sources.update({cue: work / f"screen{suffix}.mkv" for cue in part})
    timings = json.loads((work / "durations.json").read_text())
    scenes = [("preview", timings["preview"] + .8)]
    for cue in timings:
        if cue != "preview":
            start, end, _ = marks[cue]
            scenes.append((cue, round((end - start) * FPS) / FPS))
    (work / "clips").mkdir(exist_ok=True)
    narration = make_voice(work, scenes)
    with ThreadPoolExecutor(max_workers=2) as pool:
        clips = list(pool.map(lambda scene: render_scene(work, scene[0], marks, scene[1], sources, reuse), scenes))
    elapsed = 0
    timeline = ["cue\tstart seconds\tend seconds"]
    for cue, duration in scenes:
        frames = round(duration * FPS)
        timeline.append(f"{cue}\t{elapsed/FPS:.3f}\t{(elapsed+frames)/FPS:.3f}")
        elapsed += frames
    (FILM / "plan/timeline.tsv").write_text("\n".join(timeline) + "\n")
    playlist = work / "clips/join.txt"
    playlist.write_text("".join(f"file '{clip.name}'\n" for clip in clips))
    ff("-f", "concat", "-safe", "1", "-i", playlist, "-i", narration,
       "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af", loudness(narration),
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-map_metadata", "-1",
       "-movflags", "+faststart", output)


if __name__ == "__main__":
    main()
