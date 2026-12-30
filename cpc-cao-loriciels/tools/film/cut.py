#!/usr/bin/env python3
"""Cut the two recorded CPC takes and mix their matching narration."""
from bisect import bisect_right
from dataclasses import dataclass
from pathlib import Path
import subprocess
import sys
import wave

from PIL import Image

from cues import Cue, DRAW, REOPEN

FPS = 30
CPC_FPS = 50
RATE = 22050
SIZE = (960, 540)
TITLE = 'A covered firewood rack in C.A.O. by Loriciels (Amstrad CPC, 1986)'
FRAMING = {
    'screen': (64, 82, 704, 482),
    'prompt': (64, 122, 704, 482),
    'coords': (64, 158, 640, 482),
    'settings': (64, 82, 704, 458),
    'hero': (188, 84, 574, 302),
    'opening': (144, 82, 624, 352),
}


@dataclass
class Segment:
    folder: Path
    cue: Cue
    first: int
    length: int
    still: Path | None = None
    disk_wait: tuple[int, int] | None = None
    detail: int | None = None


def segments(folder, cues, opening):
    starts = {}
    for line in (folder / 'events.log').read_text().splitlines():
        frame, _, operation = line.partition('\t')
        if operation.startswith('M '):
            starts[operation[2:]] = int(frame)
        elif operation == 'END':
            starts['end'] = int(frame)
    for i, cue in enumerate(cues):
        first = starts[cue.name]
        tail = cues[i + 1].name if i + 1 < len(cues) else 'end'
        if cue.name == 'save':
            # End the first take after the spoken line and a hold at the prompt.
            length = min(starts['after-save'] - first, 480)
        else:
            length = starts[tail] - first
        disk_wait = None
        if cue.name == 'load':
            disk_wait = starts['load-cut-in'], starts['load-cut-out']
            length -= disk_wait[1] - disk_wait[0]
        yield Segment(folder, cue, first, length, opening if cue.name == 'opening' else None,
                      disk_wait, starts.get('assembled-detail') if cue.name == 'all' else None)


def move_crop(start, end, progress):
    fraction = max(0, min(progress, 1))
    ease = fraction * fraction * (3 - 2 * fraction)
    return tuple(round(a + (b - a) * ease) for a, b in zip(FRAMING[start], FRAMING[end]))


def crop(path, box):
    with Image.open(path) as original:
        image = original.convert('RGB').crop(box)
    ratio = min(SIZE[0] / image.width, SIZE[1] / image.height)
    image = image.resize((round(image.width * ratio), round(image.height * ratio)),
                         Image.Resampling.NEAREST)
    if image.size == SIZE:
        return image.tobytes()
    canvas = Image.new('RGB', SIZE)
    canvas.paste(image, ((SIZE[0] - image.width) // 2, (SIZE[1] - image.height) // 2))
    return canvas.tobytes()


def mix_audio(timeline, out):
    with wave.open(str(out), 'wb') as mix:
        mix.setparams((1, 2, RATE, 0, 'NONE', 'not compressed'))
        for start, end, segment in timeline:
            with wave.open(str(segment.folder / 'voice' / (segment.cue.name + '.wav'))) as clip:
                if (clip.getnchannels(), clip.getsampwidth(), clip.getframerate()) != (1, 2, RATE):
                    raise ValueError('Unexpected voice clip format')
                delay = round(RATE * .10)
                room = round(end * RATE / FPS) - round(start * RATE / FPS)
                trailing = room - delay - clip.getnframes()
                if trailing < 0:
                    raise ValueError(f'{segment.cue.name} has too little room for its voice clip')
                mix.writeframes(bytes(delay * 2))
                mix.writeframes(clip.readframes(clip.getnframes()))
                mix.writeframes(bytes(trailing * 2))


def encode(timeline, audio, output):
    frames = {}
    for _, _, segment in timeline:
        if segment.folder not in frames:
            paths = sorted((segment.folder / 'f').glob('*.png'))
            frames[segment.folder] = [int(path.stem) for path in paths], paths
    command = [
        'nice', '-n', '10', 'ffmpeg', '-nostdin', '-y', '-v', 'warning', '-filter_threads', '2',
        '-f', 'rawvideo', '-pixel_format', 'rgb24', '-video_size', '960x540',
        '-framerate', str(FPS), '-i', 'pipe:0', '-i', str(audio),
        '-vf', 'scale=1920:1080:flags=neighbor,format=yuv420p',
        '-af', 'loudnorm=I=-16.7:TP=-1.7:LRA=7,aresample=48000',
        '-c:v', 'libx264', '-threads', '4', '-preset', 'fast', '-crf', '17',
        '-c:a', 'aac', '-b:a', '160k', '-metadata', f'title={TITLE}',
        '-movflags', '+faststart', str(output),
    ]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as ffmpeg:
        last = None
        for start, end, segment in timeline:
            numbers, paths = frames[segment.folder]
            for output_frame in range(start, end):
                elapsed = (output_frame - start) * CPC_FPS // FPS
                source_frame = segment.first + min(elapsed, segment.length - 1)
                if segment.disk_wait and source_frame >= segment.disk_wait[0]:
                    source_frame += segment.disk_wait[1] - segment.disk_wait[0]
                box = FRAMING[segment.cue.framing]
                if segment.still:
                    box = move_crop('opening', 'hero', (output_frame - start) / (3 * FPS))
                if segment.detail and source_frame >= segment.detail:
                    box = move_crop('screen', 'hero', (source_frame - segment.detail) / 32)
                path = segment.still or paths[bisect_right(numbers, source_frame) - 1]
                cache_key = path, box
                if cache_key != last:
                    picture = crop(*cache_key)
                    last = cache_key
                ffmpeg.stdin.write(picture)
        ffmpeg.stdin.close()
        if ffmpeg.wait():
            raise subprocess.CalledProcessError(ffmpeg.returncode, command)


def main(work, output):
    draw = work / 'draw'
    reopen = work / 'reopen'
    clips = [
        *segments(draw, DRAW, reopen / 'snap' / 'reopened.png'),
        *segments(reopen, REOPEN, None),
    ]
    timeline = []
    elapsed = 0
    for clip in clips:
        start = round(elapsed * FPS / CPC_FPS)
        elapsed += clip.length
        end = round(elapsed * FPS / CPC_FPS)
        timeline.append((start, end, clip))
    (work / 'timeline.tsv').write_text(
        ''.join(f'{start / FPS:.3f}\t{end / FPS:.3f}\t{clip.cue.name}\n'
                for start, end, clip in timeline))
    audio = work / 'narration.wav'
    mix_audio(timeline, audio)
    encode(timeline, audio, output)


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
