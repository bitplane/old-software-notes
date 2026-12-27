#!/usr/bin/env python3
"""Cut the MetalMan capture to the cue sheet and master the narration."""
import csv
import json
from pathlib import Path
import re
import subprocess
import sys
import wave

from record import load_script

FPS = 30
LEAD = .27
FFMPEG = ['ffmpeg', '-y', '-nostdin', '-hide_banner', '-loglevel', 'error',
          '-filter_threads', '2', '-filter_complex_threads', '2']
WIDE = 'scale=1440:1080:flags=lanczos,pad=1920:1080:240:0:color=0x202020,setsar=1'
CANVAS = 'crop=1024:640:0:89:exact=1,scale=1728:1080:flags=lanczos,pad=1920:1080:96:0:color=0x202020,setsar=1'
ENCODER = ['-an', '-c:v', 'libx264', '-threads', '3', '-preset', 'veryfast', '-crf', '16',
           '-g', '60', '-bf', '0', '-r', str(FPS), '-pix_fmt', 'yuv420p', '-color_range', 'tv',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']


def ff(*args, **kwargs):
    return subprocess.run([*FFMPEG, *map(str, args)], check=True, **kwargs)


def framing(spec):
    if spec == 'wide':
        return ['-vf', WIDE]
    if spec == 'canvas':
        return ['-vf', CANVAS]
    if spec == 'wide-then-canvas':
        return ['-filter_complex', '[0:v]split[report][part];'
                f'[report]trim=end_frame=84,setpts=PTS-STARTPTS,{WIDE}[a];'
                f'[part]trim=start_frame=84,setpts=PTS-STARTPTS,{CANVAS}[b];'
                '[a][b]concat=n=2:v=1:a=0']
    if spec == 'status':
        return ['-filter_complex', '[0:v]split[main][strip];'
                f'[main]{WIDE}[wide];[strip]crop=258:24:766:744,scale=1032:96:flags=neighbor[inset];'
                '[wide][inset]overlay=864:976,setsar=1']
    x, y, w, h = map(int, spec.split(','))
    return ['-vf', f'crop={w}:{h}:{x}:{y}:exact=1,scale=1920:1080:flags=lanczos,setsar=1']


def cut_shot(source, start, count, spec, output):
    ff('-ss', f'{start/FPS:.7f}', '-i', source, *framing(spec), '-frames:v', count,
       *ENCODER, output)
    count_expected = str(count)
    count_written = subprocess.check_output([
        'ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=nb_frames',
        '-of', 'default=nw=1:nk=1', str(output),
    ], text=True).strip()
    if count_written != count_expected:
        raise RuntimeError(f'{output.name} has {count_written} frames, expected {count_expected}')


def voice(sequence, output):
    with wave.open('audio/A1.wav') as first:
        params = first.getparams()
    with wave.open(str(output), 'wb') as mix:
        mix.setparams(params)
        frame_at = 0
        for key, count in sequence:
            length = round((frame_at + count) * params.framerate / FPS) - round(frame_at * params.framerate / FPS)
            frame_at += count
            with wave.open(f'audio/{key}.wav') as cue:
                if cue.getparams()[:3] != params[:3]:
                    raise ValueError(f'Unexpected audio format for {key}')
                speech = cue.readframes(cue.getnframes())
                head = round(LEAD * params.framerate)
                tail = length - head - cue.getnframes()
                if tail < 0:
                    raise ValueError(f'{key} is longer than its shot')
                width = params.sampwidth * params.nchannels
                mix.writeframesraw(bytes(head * width) + speech + bytes(tail * width))


def audio_filter(path):
    base = 'pan=stereo|c0=c0|c1=c0,loudnorm=I=-16.5:TP=-3.8:LRA=6'
    analysis = ff('-loglevel', 'info', '-nostats', '-i', path, '-af', base + ':print_format=json',
                  '-f', 'null', '-', capture_output=True, text=True)
    values = json.loads(re.findall(r'\{[^{}]+\}', analysis.stderr)[-1])
    fields = ('measured_I', 'measured_LRA', 'measured_TP', 'measured_thresh', 'offset')
    names = ('input_i', 'input_lra', 'input_tp', 'input_thresh', 'target_offset')
    return base + ':' + ':'.join(f'{field}={values[name]}' for field, name in zip(fields, names)) + ':linear=true'


def main(take, output):
    clips = take / 'clips'
    clips.mkdir(exist_ok=True)
    sequence = []
    timeline = []
    frame_at = 0
    shots = {}
    for track in ('opening', 'build', 'finish'):
        timing_file = take / f'{track}.tsv'
        if track == 'finish' and not timing_file.exists():
            continue
        with timing_file.open() as timing:
            for key, begin, count in csv.reader(timing, delimiter='\t'):
                shots[key] = (take / f'{track}.mkv', int(begin), int(count))
    for key, duration, spec, _ in load_script():
        source, begin, count = shots[key]
        if count != round(duration * FPS):
            raise ValueError(f'{key} timing differs from the script')
        print(f'{frame_at/FPS:6.2f}  {key}  {spec}', flush=True)
        cut_shot(source, begin, count, spec, clips / f'{key}.mp4')
        sequence.append((key, count))
        timeline.append(f'{key}\t{frame_at/FPS:.3f}\t{(frame_at+count)/FPS:.3f}\t{spec}\n')
        frame_at += count
    mix = take / 'mix.wav'
    voice(sequence, mix)
    (take / 'timeline.tsv').write_text('Beat\tStart (s)\tEnd (s)\tFraming\n' + ''.join(timeline))
    order = take / 'concat.txt'
    order.write_text(''.join(f"file 'clips/{key}.mp4'\n" for key, _ in sequence))
    ff('-f', 'concat', '-safe', '1', '-i', order, '-i', mix, '-map', '0:v:0', '-map', '1:a:0',
       '-c:v', 'copy', '-af', audio_filter(mix), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
       '-map_metadata', '-1', '-movflags', '+faststart', output)


if __name__ == '__main__':
    main(Path(sys.argv[1]), Path(sys.argv[2]))
