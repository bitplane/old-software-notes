#!/usr/bin/env python3
"""Cut one MINOS capture against the workshop narration."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import json
from pathlib import Path
import subprocess
import wave

from PIL import Image, ImageDraw, ImageFont

FPS = 30
WIDTH, HEIGHT = 1920, 1080
REGULAR = '/usr/share/fonts/truetype/lato/Lato-Regular.ttf'
BOLD = '/usr/share/fonts/truetype/lato/Lato-Bold.ttf'
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
FFMPEG = ['ffmpeg', '-nostdin', '-hide_banner', '-loglevel', 'error', '-y']


@dataclass(frozen=True)
class View:
    width: int
    height: int
    x: int
    y: int
    output_width: int = WIDTH

    def crop(self):
        return (
            f'crop={self.width}:{self.height}:{self.x}:{self.y},'
            f'scale={self.output_width}:{HEIGHT}:flags=lanczos,setsar=1,'
            f'pad={WIDTH}:{HEIGHT}:(ow-iw)/2:0:color=0x222728'
        )

    def point(self, x, y):
        return (
            round((WIDTH - self.output_width) / 2 + (x - self.x) * self.output_width / self.width),
            round((y - self.y) * HEIGHT / self.height),
        )


FULL = View(1152, 842, 0, 22, 1478)
INPUT = View(576, 324, 0, 540)
FRONT_JOINT = View(512, 288, 428, 310)
TREE = View(864, 486, 172, 94)
REPORT = View(768, 432, 384, 22)
BORES = View(448, 252, 474, 399)


@dataclass(frozen=True)
class Shot:
    name: str
    start: float
    end: float
    frames: int
    view: View
    graphic: str = ''
    entries: bool = False


def narration_rows(script):
    for line in script.read_text().splitlines():
        if line and not line.startswith('#'):
            _, name, _, pause = line.split('|')
            yield name, float(pause)


def read_voice(take, name):
    with wave.open(str(take / 'voice' / f'{name}.wav'), 'rb') as wav:
        return wav.getparams(), wav.readframes(wav.getnframes())


def sequence(marks, name, frames):
    """Frame the whole app through selections, with inserts at action marks."""
    mark = marks[name]
    start, end = mark['start'], mark['end']

    def one(view=FULL, graphic='', entries=False):
        return [Shot(name, start, end, frames, view, graphic, entries)]

    def two(cut, fraction, first, second, graphic='', entries=False):
        first_frames = round(frames * fraction)
        return [
            Shot(name, start, cut, first_frames, first, entries=entries),
            Shot(name, cut, end, frames - first_frames, second, graphic),
        ]

    if name == 'a1':
        return one(graphic='title')
    if name == 'a3':
        return two(mark['cues']['front'] + .55, .34, FULL, FRONT_JOINT, 'sound')
    if name == 'b2':
        return two(mark['keys'][0][0] - .08, .16, FULL, INPUT)
    if name == 'd4':
        return two(start + .95, .20, REPORT, FULL)
    if name == 'e1':
        return two(mark['cues']['tree'] + .4, .44, FULL, TREE)
    if name == 'e2':
        measured = mark['cues']['distance'] + .20
        first = round(frames * .48)
        second = round(frames * .18)
        return [
            Shot(name, start, measured, first, FULL, entries=True),
            Shot(name, measured, measured + 1.04, second, REPORT),
            Shot(name, measured + 1.04, end, frames - first - second, FRONT_JOINT, 'pitch'),
        ]
    if name == 'e3':
        return one(FRONT_JOINT, 'clearance')
    if name == 'e4':
        first_frames = round(frames * .79)
        return [
            Shot(name, start, mark['cues']['dialog'] - .18, first_frames, FULL),
            Shot(name, mark['cues']['saved'] + .08, end, frames - first_frames, FULL),
        ]
    if name == 'lamp':
        save = marks['save-apart']
        first_frames = round(frames * .29)
        return [
            Shot(name, save['start'], save['cues']['dialog'] - .18, first_frames, FULL),
            Shot(name, start, end, frames - first_frames, FULL),
        ]
    if name in {'vrml', 'iges'}:
        end = mark['cues']['dialog'] - .14
        return one()
    if name == 'f3':
        return two(start + .75, .16, FULL, BORES)
    return one(entries=name in {'b3', 'b5', 'c1', 'd1', 'd2', 'f1'})


def draw_graphic(shot, path):
    """Draw the title and the dimension references used in the narration."""
    picture = Image.new('RGBA', (WIDTH, HEIGHT))
    draw = ImageDraw.Draw(picture)
    guide_color = '#326936'
    guide_font = ImageFont.truetype(BOLD, 34)

    def bracket(x, top, bottom, label, on_left=False):
        x, top = shot.view.point(x, top)
        _, bottom = shot.view.point(0, bottom)
        draw.line((x, top, x, bottom), fill=guide_color, width=3)
        for y in (top, bottom):
            draw.line((x - 13, y, x + 13, y), fill=guide_color, width=3)
        label_x = x - 23 if on_left else x + 22
        draw.text((label_x, (top + bottom) / 2), label, font=guide_font, fill=guide_color,
                  anchor='rm' if on_left else 'lm')

    if shot.graphic == 'title':
        draw.line((462, 196, 551, 196), fill='#3f7d82', width=4)
        draw.text((458, 226), 'A new foot for', fill='#222728', font=ImageFont.truetype(BOLD, 60))
        draw.text((458, 299), 'an old post', fill='#222728', font=ImageFont.truetype(BOLD, 60))
        draw.text((462, 389), 'MINOS 2.2  /  WINDOWS  /  1998', fill='#42565d',
                  font=ImageFont.truetype(REGULAR, 26))
    elif shot.graphic == 'pitch':
        for axis in (426, 489):
            left, y = shot.view.point(626, axis)
            right, _ = shot.view.point(740, axis)
            for x in range(left, right, 23):
                draw.line((x, y, min(x + 11, right), y), fill=guide_color, width=2)
        bracket(740, 426, 489, '80 mm')
        bracket(612, 394, 426, '40 mm', on_left=True)
        bracket(612, 489, 521, '40 mm', on_left=True)
    else:
        left, y = shot.view.point(595, 536)
        right, _ = shot.view.point(735, 536)
        for x in range(left, right, 24):
            draw.line((x, y, min(x + 13, right), y), fill=guide_color, width=3)
        draw.text((right + 22, y), 'Sound wood above', font=guide_font, fill=guide_color, anchor='lm')
        if shot.graphic == 'clearance':
            bracket(720, 494, 536, '54 mm')
    picture.save(path)


def entry_filters(shot, mark):
    """Echo exact typed entries beside MINOS's native input line."""
    duration = shot.frames / FPS
    speed = duration / (shot.end - shot.start)
    entries = mark['keys']
    filters = []
    for index, (time, value, delay) in enumerate(entries):
        if not (value.startswith('X') or value == '6') or not shot.start <= time < shot.end:
            continue
        next_time = entries[index + 1][0] if index + 1 < len(entries) else shot.end
        start = (time + len(value) * delay * .35 - shot.start) * speed
        end = min(duration, max(start + .42, min((next_time - shot.start) * speed, start + 1.6)))
        label = 'Radius 6 mm' if value == '6' else value
        filters.append(
            f"drawtext=fontfile={MONO}:text='{label}':fontcolor=0x123944:"
            f"fontsize=29:x=372:y=953:box=1:boxcolor=white@0.94:boxborderw=5:"
            f"enable='between(t,{start:.3f},{end:.3f})'"
        )
    return filters


def render(index, shot, source, output, marks):
    target = output / f'{index:02d}-{shot.name}.mp4'
    duration = shot.frames / FPS
    span = shot.end - shot.start
    # The recorder starts its monotonic timer immediately before launching x11grab.
    start = shot.start - .08
    cmd = FFMPEG + [
        '-filter_complex_threads', '2', '-ss', f'{start:.6f}',
        '-t', f'{span:.6f}', '-i', str(source),
    ]
    filters = [
        f'setpts={duration / span:.9f}*(PTS-STARTPTS)',
        f'fps={FPS}', shot.view.crop(), 'format=yuv420p',
    ]
    if shot.entries:
        filters.extend(entry_filters(shot, marks[shot.name]))
    filters.append('tpad=stop_mode=clone:stop_duration=0.15')
    video = '[0:v]' + ','.join(filters)
    if shot.graphic:
        graphic = output / f'{shot.graphic}.png'
        draw_graphic(shot, graphic)
        cmd += ['-i', str(graphic)]
        enable = ":enable='lt(t,5.4)'" if shot.graphic == 'title' else ''
        video += f'[client];[client][1:v]overlay=0:0{enable}'
    cmd += [
        '-filter_complex', video + '[v]', '-map', '[v]', '-frames:v', str(shot.frames),
        '-an', '-c:v', 'libx264', '-threads', '3', '-preset', 'fast', '-crf', '17',
        '-g', '60', '-pix_fmt', 'yuv420p', str(target),
    ]
    subprocess.run(cmd, check=True)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('take', type=Path)
    parser.add_argument('script', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    take = args.take.resolve()
    marks = {}
    sources = {}
    for part in ('build', 'finish'):
        path = take / f'{part}.json'
        if path.exists():
            rows = json.loads(path.read_text())
            marks.update(rows)
            sources.update({name: take / f'{part}.mkv' for name in rows})
    output = take / 'edit'
    output.mkdir(exist_ok=True)
    shots = []
    position = 0
    cue_sheet = []
    audio_out = output / 'narration.wav'
    with wave.open(str(audio_out), 'wb') as narration:
        for name, pause in narration_rows(args.script):
            params, voice = read_voice(take, name)
            if not shots:
                narration.setparams(params)
            lead = round(params.framerate * (.35 if not shots else .26))
            silence = bytes(lead * params.sampwidth)
            frames = round(FPS * (params.nframes / params.framerate + pause + lead / params.framerate))
            sequence_shots = sequence(marks, name, frames)
            end_position = position + frames
            end_sample = round(end_position * params.framerate / FPS)
            start_sample = round(position * params.framerate / FPS)
            rest = end_sample - start_sample - lead - params.nframes
            narration.writeframes(silence + voice + bytes(rest * params.sampwidth))
            cue_sheet.append({'voice': name, 'start_frame': position, 'frames': frames})
            shots.extend(sequence_shots)
            position = end_position
    (output / 'timing.json').write_text(json.dumps(cue_sheet, indent=2) + '\n')

    with ThreadPoolExecutor(max_workers=4) as workers:
        futures = [workers.submit(render, n, shot, sources[shot.name], output, marks) for n, shot in enumerate(shots)]
        paths = []
        for future in futures:
            path = future.result()
            paths.append(path)
            print(path.name, flush=True)
    playlist = output / 'concat.txt'
    playlist.write_text(''.join(f"file '{path.name}'\n" for path in paths))
    subprocess.run(FFMPEG + [
        '-f', 'concat', '-safe', '0', '-i', str(playlist),
        '-i', str(audio_out), '-map', '0:v:0', '-map', '1:a:0',
        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=7',
        '-movflags', '+faststart', str(args.output),
    ], check=True)


if __name__ == '__main__':
    main()
