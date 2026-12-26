#!/usr/bin/env python3
"""Frame the real screen capture and lay the recorded narration against it."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
from pathlib import Path
import re
import subprocess as sp
import wave

from narrate import cues
from shoot import FPS, SPOKEN_LEAD

# Each rectangle is in source display pixels. The tighter frames show the
# pointer and the pertinent controls at the same time whenever possible.
RECTANGLES = {
    'editor': (23, 4, 1200, 844),
    'options': (23, 4, 1198, 674),
    'setup': (284, 270, 720, 406),
    'file': (23, 4, 1174, 660),
    'library': (24, 36, 976, 550),
    'tools': (23, 4, 768, 432),
    'plan': (106, 240, 960, 540),
    'westarea': (80, 353, 600, 338),
    'picker': (288, 195, 720, 406),
    'westpick': (238, 190, 720, 406),
    'eastpick': (330, 190, 720, 406),
    'middle': (345, 326, 480, 270),
    'westdetail': (286, 407, 384, 216),
    'eastdetail': (568, 407, 384, 216),
    'weststatus': (286, 407, 384, 216),
    'leadstatus': (110, 383, 480, 270),
    'toolbar': (570, 4, 600, 338),
    'palette': (289, 194, 650, 366),
    'font': (23, 4, 640, 360),
    'label': (322, 418, 550, 310),
}
STATUS = {'weststatus', 'leadstatus', 'label'}
# Hold on the populated dialog or highlighted menu entry during the narration.
# The next shot shows the result of accepting the setting or choosing the tool.
HOLD_AT = {'setup-title': 3.77, 'snap': 4.96, 'library-menu': 2.085,
           'library': 5.79, 'straight-menu': 2.02, 'join-menu': 2.065, 'font': 3.77}



def ffmpeg(*args):
    return sp.run(['ffmpeg', '-hide_banner', '-nostdin', '-y', *map(str, args)],
                  check=True, text=True, stdout=sp.DEVNULL, stderr=sp.PIPE)


def shot(raw, destination, entry):
    framing = entry['framing']
    x, y, width, height = RECTANGLES[framing]
    trim_start = math.ceil(entry['start'] * FPS) / FPS
    duration = entry['frames'] / FPS
    source_duration = min(entry['end'] - trim_start, HOLD_AT.get(destination.stem, duration))
    base = (f'crop={width}:{height}:{x}:{y},'
            'scale=1920:1080:force_original_aspect_ratio=decrease:'
            'force_divisible_by=2:flags=lanczos,setsar=1,pad=1920:1080:(ow-iw)/2:(oh-ih)/2')
    finish = (f'tpad=stop_mode=clone:stop_duration={max(.2, duration - source_duration + .2)},'
              f'fps={FPS},setsar=1,format=yuv420p')
    if framing in STATUS:
        graph = (f'[0:v]trim=duration={source_duration},split[view][status];[view]{base}[wide];'
                 '[status]crop=580:24:245:820,scale=1740:72:flags=neighbor,'
                 'pad=1746:78:3:3:color=0x3c4754[bar];'
                 f'[wide][bar]overlay=87:951,{finish}[v]')
    else:
        graph = f'[0:v]trim=duration={source_duration},{base},{finish}[v]'
    ffmpeg('-loglevel', 'error', '-threads', 2, '-ss', f'{trim_start:.6f}', '-i', raw,
           '-filter_complex_threads', 2, '-filter_complex', graph, '-map', '[v]', '-an',
           '-frames:v', entry['frames'], '-c:v', 'libx264', '-threads', 3, '-preset', 'fast',
           '-crf', '18', '-pix_fmt', 'yuv420p', destination)


def narration(audio, output, take):
    with wave.open(str(output), 'wb') as out:
        out.setparams((1, 2, 22050, 0, 'NONE', 'not compressed'))
        end_frame = 0
        samples_written = 0
        for name, *_ in cues():
            end_frame += take[name]['frames']
            with wave.open(str(audio / f'{name}.wav')) as wav:
                if (wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) != (1, 2, 22050):
                    raise ValueError(f'Unexpected WAV format in {name}')
                lead = round(SPOKEN_LEAD * 22050)
                out.writeframesraw(b'\0\0' * lead)
                out.writeframesraw(wav.readframes(wav.getnframes()))
                samples_written += lead + wav.getnframes()
            silence = round(end_frame * 22050 / FPS) - samples_written
            if silence < 0:
                raise ValueError(f'Narration overruns {name}')
            out.writeframesraw(b'\0\0' * silence)
            samples_written += silence


def mux(concat, voice, output):
    target = 'loudnorm=I=-16.5:TP=-2.0:LRA=7'
    measurement = ffmpeg('-i', voice, '-af', target + ':print_format=json', '-f', 'null', '-')
    levels = json.loads(re.search(r'\{[^{}]*"input_i"[^{}]*\}', measurement.stderr, re.S)[0])
    fields = dict(measured_I='input_i', measured_TP='input_tp', measured_LRA='input_lra',
                  measured_thresh='input_thresh', offset='target_offset')
    norm = target + ':linear=true' + ''.join(f':{option}={levels[field]}'
                                             for option, field in fields.items())
    with wave.open(str(voice)) as wav:
        samples = round(wav.getnframes() / wav.getframerate() * 48000)
    norm += f',aresample=48000,asetpts=N/SR/TB,atrim=end_sample={samples}'
    ffmpeg('-loglevel', 'error', '-f', 'concat', '-safe', 0, '-i', concat, '-i', voice,
           '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', norm, '-ar', 48000,
           '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('take', type=Path)
    parser.add_argument('audio', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    take = json.loads((args.take / 'take.json').read_text())
    work = args.take / 'edit'
    work.mkdir(exist_ok=True)
    concat = work / 'shots.ffconcat'
    clips = [(name, work / f'{name}.mp4') for name, *_ in cues()]
    raw = args.take / 'capture.mkv'
    with ThreadPoolExecutor(max_workers=3) as encoder:
        jobs = [(name, encoder.submit(shot, raw, path, take[name])) for name, path in clips]
        for name, job in jobs:
            try:
                job.result()
            except sp.CalledProcessError as exc:
                raise RuntimeError(f'{name}: {exc.stderr}') from exc
            print(name, flush=True)
    concat.write_text('ffconcat version 1.0\n' + ''.join(
        f"file '{clip.name}'\nduration {take[name]['frames'] / FPS:.8f}\n" for name, clip in clips))
    voice = work / 'narration.wav'
    narration(args.audio, voice, take)
    mux(concat, voice, args.output)


if __name__ == '__main__':
    main()
