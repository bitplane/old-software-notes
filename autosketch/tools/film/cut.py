"""Cut the captured AutoSketch cues, assemble the narration and encode the film."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from subprocess import run
import wave

FPS = 30
VOICE_RATE = 22050
SAMPLES_PER_FRAME = VOICE_RATE // FPS
FFMPEG = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y"]


def seconds(frames):
    return f"{frames / FPS:.6f}"


def assemble(capture, voice, output):
    timeline = json.loads((capture / "timeline.json").read_text())
    edit = output.parent / "cut"
    edit.mkdir(parents=True, exist_ok=True)
    audio, jobs, frame = bytearray(), [], 0
    cue_points = []
    for beat in timeline:
        start, end = (round(beat[key] * FPS) for key in ("start", "end"))
        length = end - start
        audio_start = (frame + round(beat["voice"] * FPS)) * SAMPLES_PER_FRAME
        cue_points.append((frame, beat["cue"]))
        with wave.open(str(voice / f'{beat["cue"]}.wav'), "rb") as clip:
            assert (clip.getframerate(), clip.getnchannels(), clip.getsampwidth()) == (
                VOICE_RATE, 1, 2)
            samples = clip.readframes(clip.getnframes())
        audio.extend(b"\0" * (audio_start * 2 - len(audio)))
        audio.extend(samples)
        frame += length

        crops = beat["frames"]
        for i, crop in enumerate(crops):
            first = round(crop["at"] * FPS)
            last = round(crops[i + 1]["at"] * FPS) if i + 1 < len(crops) else end
            if first == last:
                continue
            filters = ["fps=30"]
            if crop["crop"]:
                w, h, x, y = crop["crop"]
                filters += [f"crop={w}:{h}:{x}:{y}", "scale=1920:1080:flags=lanczos"]
            else:
                filters += ["scale=1440:1080:flags=lanczos", "pad=1920:1080:240:0:0x202020"]
            if beat is timeline[-1] and last == end:
                filters += [f"fade=t=out:s={max(0, last - first - 21)}:n=20"]
            jobs.append((beat["source"], first, last - first, ",".join(filters)))
    audio.extend(b"\0" * (frame * SAMPLES_PER_FRAME * 2 - len(audio)))

    def encode(item):
        index, (source, start, count, filters) = item
        path = edit / f"{index:03}.mp4"
        run(FFMPEG + [
            "-ss", seconds(start), "-threads", "2", "-i", str(capture / f"{source}.mkv"),
            "-filter_threads", "2", "-vf", filters, "-frames:v", str(count), "-an",
            "-c:v", "libx264", "-threads", "4", "-preset", "fast", "-crf", "17",
            "-pix_fmt", "yuv420p", "-bf", "0", "-video_track_timescale", "30000",
            str(path),
        ], check=True)
        return path.name

    with ThreadPoolExecutor(3) as pool:
        parts = list(pool.map(encode, enumerate(jobs)))
    (edit / "parts.txt").write_text("".join(f"file {name}\n" for name in parts))

    with wave.open(str(edit / "narration.wav"), "wb") as wav:
        wav.setparams((1, 2, VOICE_RATE, 0, "NONE", "not compressed"))
        wav.writeframes(audio)
    run(FFMPEG + [
        "-f", "concat", "-safe", "0", "-i", str(edit / "parts.txt"),
        "-i", str(edit / "narration.wav"), "-c:v", "copy", "-c:a", "aac",
        "-bsf:v", "setts=pts=N*1000:dts=N*1000:duration=1000",
        "-video_track_timescale", "30000", "-af", "loudnorm=I=-16.5:TP=-1.8:LRA=7", "-ar", "48000", "-b:a", "128k",
        "-movflags", "+faststart", str(output),
    ], check=True)
    for frame, cue in cue_points:
        print(f"{seconds(frame)} {cue}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("voice", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    assemble(args.capture, args.voice, args.output)


if __name__ == "__main__":
    main()
