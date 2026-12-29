#!/usr/bin/env python3
"""Cut the Personal Patterns film and render its actual PostScript prints."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import wave

from PIL import Image, ImageDraw, ImageFont

FPS = 30
WIDTH, HEIGHT = 1920, 1080
MATTE = "#171c22"
WHITE = "#f4f6f7"
MUTED = "#b8c6d2"
ACCENT = "#9cc8ec"
FONT_DIR = Path("/usr/share/fonts/truetype/lato")
CHAPTERS = {
    "01a": "At the wheel",
    "02a": "Fit the arm",
    "03a": "Choose the blouse",
    "04a": "Check the sleeve",
    "05a": "Print the front",
    "06": "Back to the bench",
}

def render_prints(drawings, pages):
    pages.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pp4-print-") as directory:
        temporary = Path(directory)
        for document, count in [("PROOF", 1), ("FRONT", 6)]:
            source = f"{document}.ps"
            shutil.copyfile(drawings / source, temporary / source)
            subprocess.run(
                ["gs", "-q", "-dSAFER", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pnggray",
                 "-r150", "-o", f"{document}-%d.png", source],
                cwd=temporary, check=True,
            )
            actual = sorted(temporary.glob(f"{document}-*.png"))
            if len(actual) != count:
                raise ValueError(f"{document} produced {len(actual)} sheets, expected {count}")
            for page in actual:
                shutil.copyfile(page, pages / page.name)

def font(size, weight="Regular"):
    return ImageFont.truetype(str(FONT_DIR / f"Lato-{weight}.ttf"), size)

def heading(draw, x, y, title, detail):
    draw.text((x, y), title, font=font(64, "Bold"), fill=WHITE)
    draw.text((x + 3, y + 91), detail, font=font(34), fill=MUTED)

def proof_card(pages, detail):
    image = Image.new("RGB", (WIDTH, HEIGHT), MATTE)
    draw = ImageDraw.Draw(image)
    with Image.open(pages / "PROOF-1.png") as proof:
        if detail:
            proof = proof.crop((0, 0, round(proof.width * .81), round(proof.height * .73)))
        proof.thumbnail((875, 900), Image.Resampling.LANCZOS)
        x, y = 555 - proof.width // 2, (HEIGHT - proof.height) // 2
        image.paste(proof, (x, y))
    heading(draw, 1100, 391, "Proof at 35%", "One US Letter sheet")
    return image

def tile_card(pages, state):
    image = Image.new("RGB", (WIDTH, HEIGHT), MATTE)
    draw = ImageDraw.Draw(image)
    tile_w, tile_h = 355, 459
    left, top, gap = 92, 75, 6
    for col in range(3):
        x = left + col * (tile_w + gap)
        for row in range(2):
            y = top + row * (tile_h + gap)
            page = col * 2 + row + 1
            with Image.open(pages / f"FRONT-{page}.png") as tile:
                image.paste(tile.resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y))
            tag_x, tag_y = x + 191, y + 404
            draw.rounded_rectangle(
                (tag_x - 19, tag_y - 18, tag_x + 19, tag_y + 18),
                radius=7, fill="#26455b",
            )
            draw.text((tag_x, tag_y - 1), str(page), font=font(26, "Bold"), fill=WHITE, anchor="mm")
        if state == f"strip-{col + 1}":
            draw.rectangle((x - 3, top - 3, x + tile_w + 2, top + 2 * tile_h + gap + 2),
                           outline=ACCENT, width=5)
    heading(draw, 1245, 324, "Front at 100%", "Six US Letter sheets")
    if state == "trim":
        with Image.open(pages / "FRONT-1.png") as tile:
            trim = tile.crop((round(tile.width * .30), round(tile.height * .965),
                              round(tile.width * .70), tile.height))
            trim = trim.resize((540, 61), Image.Resampling.LANCZOS)
            image.paste(trim, (1248, 494))
        draw.text((1248, 569), "Align the pattern lines", font=font(33), fill=ACCENT)
    if state == "actual":
        draw.text((1248, 504), "Print at Actual Size", font=font(36, "Bold"), fill=ACCENT)
    return image

def print_inserts(entry, pages, edits):
    beats = entry["beats"]
    if entry["shot"] == "proof":
        shots = [(0, "whole"), (round(beats[1] * FPS), "detail")]
        make_card = lambda state: proof_card(pages, state == "detail")
    else:
        strip = beats[1]
        shots = [(0, "all"), (round((strip + .12) * FPS), "strip-1"),
                 (round((strip + 1.48) * FPS), "strip-2"),
                 (round((strip + 2.80) * FPS), "strip-3"),
                 (round(beats[2] * FPS), "trim"), (round(beats[3] * FPS), "actual")]
        make_card = lambda state: tile_card(pages, state)
    ends = [start for start, _ in shots[1:]] + [entry["frames"]]
    for (start, state), end in zip(shots, ends):
        path = edits / f'{entry["cue"]}-{state}.png'
        make_card(state).save(path)
        yield path, end - start

def ffmpeg(*args, **kwargs):
    return subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-nostdin", *map(str, args)], check=True, **kwargs,
    )

def encode(destination, source, frames, crop=None):
    if crop is None:
        source_args = ["-loop", "1", "-framerate", str(FPS), "-i", source]
        filters = "scale=iw:ih:out_color_matrix=bt709,setsar=1"
    else:
        source_args = ["-i", source]
        w, h = crop[2:]
        scaled_w = 2 * round(w * 1008 / h / 2)
        filters = (
            f"crop={w}:{h}:{crop[0]}:{crop[1]},"
            f"scale={scaled_w}:1008:flags=lanczos:out_color_matrix=bt709,"
            f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color={MATTE},setsar=1"
        )
    ffmpeg(
        "-filter_threads", 2, *source_args, "-vf", filters, "-an",
        "-frames:v", frames, "-r", FPS, "-c:v", "libx264", "-preset", "fast",
        "-tune", "stillimage", "-crf", 17, "-threads", 5, "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-video_track_timescale", 30000, "-movie_timescale", 30000, destination,
    )

def print_cut(source, total):
    # The brief glimpse of the file-output prompt is outside the tutorial cut.
    # This sample lies outside Blouses and inside the prompt when it appears.
    sample = ffmpeg(
        "-i", source, "-vf", "format=rgb24,crop=1:1:234:149",
        "-f", "rawvideo", "-", stdout=subprocess.PIPE,
    ).stdout
    background = sample[:3]
    for index in range(max(0, total - 115), total):
        pixel = sample[index * 3:index * 3 + 3]
        if pixel and sum(abs(a - b) for a, b in zip(pixel, background)) > 100:
            return index
    return total

def audio_track(work, timeline, destination):
    with wave.open(str(destination), "wb") as out:
        out.setparams((1, 2, 22050, 0, "NONE", "not compressed"))
        for entry in timeline:
            with wave.open(str(work / "audio" / f'{entry["cue"]}.wav'), "rb") as clip:
                samples = entry["frames"] * 735
                if clip.getnframes() < samples:
                    raise ValueError(f'Short audio for cue {entry["cue"]}')
                out.writeframes(clip.readframes(samples))

def metadata(timeline, destination):
    entries = []
    elapsed = 0
    for entry in timeline:
        cue = entry["cue"]
        if cue in CHAPTERS:
            entries.append((elapsed, CHAPTERS[cue]))
        elapsed += entry["frames"]
    lines = [";FFMETADATA1", "title=A potter’s work blouse in Personal Patterns 4 Deluxe"]
    ends = [start for start, _ in entries[1:]] + [elapsed]
    for (start, title), end in zip(entries, ends):
        lines.extend(["[CHAPTER]", "TIMEBASE=1/30", f"START={start}", f"END={end}", f"title={title}"])
    destination.write_text("\n".join(lines) + "\n")

def loudness_adjustment(audio):
    measurement = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-i", str(audio),
         "-af", "ebur128=peak=true", "-f", "null", "-"],
        check=True, capture_output=True, text=True,
    ).stderr.rsplit("Summary:", 1)[1]
    level = float(re.search(r"I:\s+(-?\d+\.\d+) LUFS", measurement)[1])
    peak = float(re.search(r"Peak:\s+(-?\d+\.\d+) dBFS", measurement)[1])
    return min(-16.5 - level, -1.5 - peak)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work", type=Path)
    parser.add_argument("drawings", type=Path, help="folder containing the take's PROOF.ps and FRONT.ps")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    work = args.work.resolve()
    timeline = json.loads((work / "timeline.json").read_text())
    edits = work / "edits"
    pages = work / "pages"
    edits.mkdir(exist_ok=True)
    render_prints(args.drawings, pages)
    clips = []
    for entry in timeline:
        cue = entry["cue"]
        print(f'Cut {cue}', flush=True)
        if entry["crop"] is not None:
            source = work / "capture" / f"{cue}.mkv"
            count = entry["frames"]
            if cue in {"05a", "05b"}:
                count = print_cut(source, count)
                print(f"  Print click cut at frame {count} of {entry['frames']}", flush=True)
                entry["frames"] = count
            destination = edits / f"{cue}.mp4"
            encode(destination, source, count, entry["crop"])
            clips.append(destination)
        else:
            for image, frames in print_inserts(entry, pages, edits):
                destination = image.with_suffix(".mp4")
                encode(destination, image, frames)
                clips.append(destination)
    listing = edits / "clips.ffconcat"
    listing.write_text("ffconcat version 1.0\n" + "".join(f"file '{p.name}'\n" for p in clips))
    audio = edits / "narration.wav"
    audio_track(work, timeline, audio)
    chapters = edits / "chapters.ffmetadata"
    metadata(timeline, chapters)
    gain = loudness_adjustment(audio)
    print(f"Narration gain {gain:+.2f} dB", flush=True)
    ffmpeg(
        "-f", "concat", "-safe", "0", "-i", listing, "-i", audio, "-i", chapters,
        "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", 2, "-map_chapters", 2,
        "-c:v", "copy", "-af", f"volume={gain:.2f}dB", "-c:a", "aac", "-b:a", "128k",
        "-ar", 48000, "-video_track_timescale", 30000, "-movie_timescale", 30000,
        "-movflags", "+faststart", args.output,
    )

if __name__ == "__main__":
    main()
