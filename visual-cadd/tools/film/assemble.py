"""Cut the live takes, frame small controls and mix the workshop narration."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import math
import re
import subprocess
import sys
import wave

from voice import WORK, wav_path

CAPTURE = WORK / 'capture'
EDIT = WORK / 'edit'
BODY = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
FPS = 30

# Rows begin at the stated time within a shot, after the capture lead-in.
# A crop is width, height, left, top in the 1280 × 900 source.
# None keeps the full editor. Finish each insert on the action it depicts.
CUTS = {
    '01': [(0, None, 'title'), (8.66, (888, 500, 203, 115), None)],
    '02': [(0, None, None), (8.52, (586, 428, 347, 247), None),
           (20.1, None, 'Absolute coordinates   X, Y')],
    '03': [(0, (600, 338, 0, 0), None),
           (3.35, None, 'C2   Center  0,0'), (6.26, None, 'Rim point  60,0'),
           (15.72, None, 'Shaft rim point  12,0')],
    '04': [(0, None, 'Left hole center  −38,0'), (8.72, None, 'Right hole center  38,0'),
           (18.91, None, None)],
    '05': [(0, None, 'Layer 1   Yellow'), (6.32, None, 'Single Line   46,0  →  54,0')],
    '06': [(0, None, None), (4.18, (624, 352, 0, 0), None),
           (16.0, None, 'Copy center  0,0')],
    '07': [(0, (888, 500, 158, 117), None)],
    '08': [(0, (600, 440, 340, 230), None), (7.9, None, 'TL   Text Line')],
    '09': [(0, None, None), (10.2, None, 'DL   Linear Dimension   ·   SN   Center Snap'),
           (23.1, (668, 376, 270, 372), None)],
    '10': [(0, None, 'DD   Diameter'), (5.7, (544, 306, 478, 349), None),
           (8.2, None, None), (15.7, (512, 288, 29, 322), None)],
    '11': [(0, None, 'DL   Linear Dimension   ·   SQ   Quadrant Snap'),
           (12.5, (800, 450, 250, 398), None)],
    '12': [(0, None, None), (1.32, (820, 460, 0, 69), None),
           (9.75, None, None)],
    '13': [(0, None, None), (4.9, None, None), (10.85, (890, 730, 194, 112), None)],
}

def ffmpeg(*args, **kwargs):
    return subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error',
                           '-y', *map(str, args)], check=True, **kwargs)

def draw(text, font, size, px, py, *, color='white', box=False):
    options = ':box=1:boxcolor=0x10151C@0.94:boxborderw=10' if box else ''
    return (f"drawtext=fontfile={font}:text='{text}':fontsize={size}:fontcolor={color}"
            f":x={px}:y={py}{options}")

def picture(crop, label):
    filters = []
    if crop:
        filters.append('crop=' + ':'.join(map(str, crop)))
    filters.extend(['scale=1920:1080:force_original_aspect_ratio=decrease:'
                    'force_divisible_by=2:flags=lanczos',
                    'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x11151A',
                    'setsar=1'])
    if label == 'title':
        filters.extend([
            'drawbox=x=225:y=899:w=520:h=124:color=0x10151C@0.96:t=fill',
            'drawbox=x=225:y=899:w=4:h=124:color=0xE8C45C:t=fill',
            draw('A new grain-mill dial', BOLD, 36, 250, 922),
            draw('VISUAL CADD 2.04  /  WINDOWS  /  1998', BODY, 18, 251, 982,
                 color='0xE8C45C'),
        ])
    elif label:
        filters.append(draw(label, MONO, 22, 242, 119, color='0xF1DB93', box=True))
    filters.extend(['fps=30', 'format=yuv420p'])
    return ','.join(filters)

def span(marks):
    return math.ceil((marks[-1]['start'] + marks[-1]['duration']) * FPS)

def take(shot, marks):
    count = span(marks)
    pieces = [(round(start * FPS), crop, label) for start, crop, label in CUTS[shot]]
    if pieces[-1][0] >= count:
        raise ValueError(f'A cut falls past the end of shot {shot}.')
    pieces.append((count, None, None))
    files = []
    for index, ((start, crop, label), (end, _, _)) in enumerate(zip(pieces, pieces[1:])):
        name = EDIT / f'{shot}-{index:02d}.mp4'
        if name.is_file():
            files.append(name)
            continue
        temporary = name.with_suffix('.working.mp4')
        # The source starts delivering images just after ffmpeg is spawned.
        # Leave the recorded preroll out of the finished clip.
        jump = 3.2 if shot == '13' and start / FPS >= 4.9 else 0
        filters = picture(crop, label)
        if jump:
            # Skip the file picker and hold the reopened view through the last line.
            filters += ',tpad=stop_mode=clone:stop_duration=3.5'
        ffmpeg('-ss', f'{0.98 + start / FPS + jump:.6f}', '-i', CAPTURE / f'{shot}.mkv',
               '-an', '-filter_threads', '1', '-vf', filters,
               '-frames:v', end - start, '-c:v', 'libx264', '-preset', 'veryfast',
               '-crf', '17', '-threads', '3', str(temporary))
        temporary.replace(name)
        files.append(name)
    print(f'Cut shot {shot}', flush=True)
    return files

def narration(shots):
    audio = EDIT / 'voice.wav'
    rate = 22050
    with wave.open(str(audio), 'wb') as out:
        out.setparams((1, 2, rate, 0, 'NONE', 'not compressed'))
        for shot, marks in shots:
            offset = 0
            for beat in marks:
                sample = round(rate * (beat['start'] + .1))
                out.writeframes(b'\0\0' * (sample - offset))
                with wave.open(str(wav_path(shot, beat['name'])), 'rb') as inp:
                    assert (inp.getnchannels(), inp.getsampwidth(), inp.getframerate()) == (1, 2, rate)
                    frames = inp.getnframes()
                    out.writeframes(inp.readframes(frames))
                offset = sample + frames
            out.writeframes(b'\0\0' * (round(span(marks) * rate / FPS) - offset))
    return audio

def level(path):
    result = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(path), '-af',
                             'highpass=f=65,ebur128=peak=true', '-f', 'null', '-'],
                            check=True, capture_output=True, text=True)
    integrated = re.findall(r'I:\s+(-?[\d.]+) LUFS', result.stderr)[-1]
    return -16.5 - float(integrated)

def assemble():
    EDIT.mkdir(exist_ok=True)
    shots = [(shot, json.loads((CAPTURE / f'{shot}.json').read_text())) for shot in CUTS]
    audio = narration(shots)
    gain = level(audio)
    with ThreadPoolExecutor(max_workers=2) as pool:
        pieces = [path for scene in pool.map(lambda args: take(*args), shots) for path in scene]
    join = EDIT / 'concat.txt'
    join.write_text(''.join(f"file '{piece.name}'\n" for piece in pieces))
    ffmpeg('-f', 'concat', '-safe', '1', '-i', join, '-i', audio, '-map', '0:v',
           '-map', '1:a', '-c:v', 'copy', '-af',
           f'highpass=f=65,volume={gain:.2f}dB,alimiter=limit=0.90:level=false:latency=true',
           '-c:a', 'aac', '-b:a', '128k', '-ar', '48000', '-movflags', '+faststart',
           '-metadata', 'title=A new grain-mill dial in Visual CADD 2.04',
           EDIT / 'visual-cadd.mp4')

if __name__ == '__main__':
    if len(sys.argv) > 1:
        EDIT.mkdir(exist_ok=True)
        for shot in sys.argv[1:]:
            take(shot, json.loads((CAPTURE / f'{shot}.json').read_text()))
    else:
        assemble()
