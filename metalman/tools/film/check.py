#!/usr/bin/env python3
"""Check the delivery video and create a contact sheet of the narrated cues."""
import csv
import json
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw

video, timeline, folder = (Path(arg) for arg in sys.argv[1:])
folder.mkdir(parents=True, exist_ok=True)
probe = json.loads(subprocess.check_output([
    'ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(video),
]))
streams = {stream['codec_type']: stream for stream in probe['streams']}
assert set(streams) == {'video', 'audio'}, streams.keys()
picture = streams['video']
assert (picture['width'], picture['height'], picture['avg_frame_rate']) == (1920, 1080, '30/1')
with timeline.open() as cues:
    beats = list(csv.DictReader(cues, delimiter='\t'))
assert round(float(beats[-1]['End (s)']) * 30) == int(picture['nb_frames'])
assert abs(float(picture['duration']) - float(streams['audio']['duration'])) < .05
subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-xerror', '-i', str(video), '-f', 'null', '-'], check=True)
width, height = 480, 294
for group in range(0, len(beats), 12):
    page = Image.new('RGB', (width * 3, height * 4), '#292929')
    draw = ImageDraw.Draw(page)
    for i, beat in enumerate(beats[group:group + 12]):
        begin, end = float(beat['Start (s)']), float(beat['End (s)'])
        when = begin + (end - begin) * .53
        key = beat['Beat']
        shot = folder / f'{key}.png'
        subprocess.run(['ffmpeg', '-y', '-nostdin', '-v', 'error', '-ss', str(when), '-i', str(video),
                        '-frames:v', '1', '-vf', 'scale=480:270', str(shot)], check=True)
        x, y = i % 3 * width, i // 3 * height
        page.paste(Image.open(shot), (x, y))
        draw.text((x + 9, y + 274), f'{key}   {when:.1f}s   {beat["Framing"]}', fill='white')
    page.save(folder / f'contact-{group//12+1}.png')
print(f'{picture["nb_frames"]} frames, {picture["duration"]} seconds, {streams["audio"]["channels"]} audio channels')
