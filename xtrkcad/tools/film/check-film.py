#!/usr/bin/env python3
"""Verify the finished media and sample each gesture for visual review."""
import argparse
import io
import json
from pathlib import Path
import re
import subprocess as sp

from PIL import Image, ImageDraw
from narrate import cues
from shoot import FPS


def probe(movie):
    return json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format',
                                       '-of', 'json', str(movie)]))


def grab(movie, seconds):
    png = sp.check_output(['ffmpeg', '-v', 'error', '-ss', f'{seconds:.5f}', '-i', str(movie),
                           '-frames:v', '1', '-vf', 'scale=480:270', '-c:v', 'png',
                           '-threads', '1', '-f', 'image2pipe', '-'])
    return Image.open(io.BytesIO(png)).convert('RGB')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('movie', type=Path)
    parser.add_argument('timeline', type=Path)
    parser.add_argument('checks', type=Path)
    args = parser.parse_args()
    args.checks.mkdir(parents=True, exist_ok=True)
    entries = json.loads(args.timeline.read_text())
    metadata = probe(args.movie)
    video, sound = metadata['streams']
    frames = sum(entry['frames'] for entry in entries.values())
    assert (video['codec_name'], video['width'], video['height'], video['avg_frame_rate'],
            video['sample_aspect_ratio'], int(video['nb_frames'])) == (
                'h264', 1920, 1080, '30/1', '1:1', frames)
    assert sound['codec_name'] == 'aac' and sound['sample_rate'] == '48000'
    assert abs(float(video['duration']) - float(sound['duration'])) < .05
    decode = sp.run(['ffmpeg', '-hide_banner', '-v', 'info', '-xerror', '-i', str(args.movie),
                     '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                    capture_output=True, text=True, check=True)
    loudness, peak = re.search(r'\bI:\s*([\-\d.]+) LUFS.*?Peak:\s*([\-\d.]+) dBFS',
                               decode.stderr.split('Summary:')[-1], re.S).groups()
    assert -17.5 <= float(loudness) <= -15.5 and float(peak) <= -1
    print(f'{frames / FPS:.2f} s, {frames} frames, {loudness} LUFS integrated, {peak} dBTP')
    start = 0
    panels = []
    for name, *_ in cues():
        duration = entries[name]['frames'] / FPS
        for fraction in (.27, .72):
            at = start + fraction * duration
            panels.append((f'{int(at) // 60}:{at % 60:05.2f}  {name}', grab(args.movie, at)))
        start += duration
    for first in range(0, len(panels), 24):
        batch = panels[first:first + 24]
        sheet = Image.new('RGB', (1920, 294 * ((len(batch) + 3) // 4)), '#28313b')
        draw = ImageDraw.Draw(sheet)
        for index, (title, picture) in enumerate(batch):
            x, y = index % 4 * 480, index // 4 * 294
            sheet.paste(picture, (x, y + 24))
            draw.text((x + 8, y + 6), title, fill='white')
        sheet.save(args.checks / f'sheet-{first // 24 + 1}.jpg', quality=88)


if __name__ == '__main__':
    main()
