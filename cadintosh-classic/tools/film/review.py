"""Check the finished cut and sample every narrated cue for review."""
from array import array
import json
import math
from pathlib import Path
import subprocess
import wave

MOVIE = Path("cut/cadintosh-classic.mp4")
STILLS = Path("cut/review")
TABLE = Path(__file__).with_name("narration.tsv")


def probe(*args):
    return subprocess.check_output(["ffprobe", "-v", "error", *args], text=True)


def ffmpeg(*args):
    return subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-nostdin", "-nostats", *map(str, args)],
        check=True, capture_output=True, text=True,
    )


def check_narration(rows):
    with wave.open("cut/narration.wav", "rb") as raw:
        rate = raw.getframerate()
        expected = array("h", raw.readframes(raw.getnframes()))
    result = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", MOVIE, "-vn", "-ac", "1", "-ar", str(rate),
         "-f", "s16le", "-"], check=True, capture_output=True,
    )
    heard = array("h", result.stdout)
    step = rate // 20

    def envelope(samples, lo, hi):
        return [math.sqrt(sum(n*n for n in samples[i:i+step]) / step)
                for i in range(lo, hi - step, step)]

    elapsed = 0.0
    matches = []
    for cue, duration, _ in rows:
        end = elapsed + float(duration)
        lo, hi = round(elapsed * rate), round(end * rate)
        a, b = envelope(expected, lo, hi), envelope(heard, lo, hi)
        score = sum(x*y for x,y in zip(a,b,strict=True)) / math.sqrt(
            sum(x*x for x in a) * sum(y*y for y in b)
        )
        matches.append((cue, score))
        elapsed = end
    weakest = min(score for _, score in matches)
    assert weakest > 0.94, matches
    print(f"{len(matches)} narration cues verified, lowest envelope match {weakest:.3f}")


def main():
    STILLS.mkdir(parents=True, exist_ok=True)
    media = json.loads(probe("-show_format", "-show_streams", "-of", "json", MOVIE))
    v, a = media["streams"]
    assert (v["codec_name"], v["width"], v["height"], v["r_frame_rate"]) == (
        "h264", 1920, 1080, "30/1",
    )
    assert (a["codec_name"], a["channels"], a["sample_rate"]) == ("aac", 2, "48000")
    rows = [line.split("\t") for line in TABLE.read_text().splitlines()]
    seconds = sum(float(duration) for _, duration, _ in rows)
    assert abs(float(media["format"]["duration"]) - seconds) < 0.12
    assert int(v["nb_frames"]) == round(seconds * 30)
    print(f"{seconds:.0f} seconds, {v['nb_frames']} frames at 1920 × 1080")
    check_narration(rows)

    measure = ffmpeg(
        "-i", MOVIE, "-vn", "-af", "ebur128=peak=true,silencedetect=n=-46dB:d=1.5",
        "-f", "null", "-",
    )
    (STILLS / "audio.log").write_text(measure.stderr)
    print(measure.stderr[measure.stderr.rfind("Integrated loudness:"):].split("[out#")[0].strip())

    frames = []
    so_far = 0
    for cue, duration, _ in rows:
        for portion in (0.27, 0.77):
            frame = round(30 * (so_far + portion * float(duration)))
            frames.append((cue, frame))
        so_far += float(duration)
    expression = "+".join(f"eq(n\\,{frame})" for _, frame in frames)
    ffmpeg("-loglevel", "error", "-i", MOVIE, "-an",
           "-vf", f"select={expression},scale=480:270",
           "-fps_mode", "vfr", "-q:v", 2, STILLS / "frame-%02d.jpg")
    for first in range(0, len(frames), 12):
        labels = []
        for index, (cue, frame) in enumerate(frames[first:first + 12], first + 1):
            labels.extend(["-label", f"{cue}  {frame / 30:.1f}s", STILLS / f"frame-{index:02d}.jpg"])
        subprocess.run(
            ["montage", "-font", "DejaVu-Sans", "-pointsize", "16", *labels,
             "-tile", "3x", "-geometry", "480x270+4+5", STILLS / f"sheet-{first // 12 + 1}.jpg"],
            check=True,
        )


if __name__ == "__main__":
    main()
