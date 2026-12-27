#!/usr/bin/env python3
"""Frame the live screen footage, assemble narration, and render the film."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
import wave

from timeline import SHOTS


def ffmpeg(*arguments, **options):
    return subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-y', *arguments],
                          check=True, **options)


def render(item):
    name, shot = item
    x, y, width, height = shot['crop']
    seconds = str(shot['seconds'])
    video_filter = (
        f'crop={width}:{height}:{x}:{y},'
        'scale=1920:1080:force_original_aspect_ratio=decrease:'
        'force_divisible_by=2:flags=neighbor,setsar=1,'
        'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:0x151a23,fps=30'
    )
    ffmpeg('-loglevel', 'error', '-filter_threads', '2', '-threads', '2',
           '-i', f'raw/{name}.mkv', '-t', seconds, '-vf', video_filter,
           '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-threads', '3',
           '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-colorspace', 'bt709',
           '-color_primaries', 'bt709', '-color_trc', 'bt709',
           f'edit/{name}.mp4')


def voice_track():
    with wave.open('edit/narration.wav', 'wb') as output:
        for index, name in enumerate(SHOTS):
            with wave.open(f'voice/{name}.wav') as source:
                if index == 0:
                    output.setparams(source.getparams())
                output.writeframes(source.readframes(source.getnframes()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('shots', nargs='*', choices=tuple(SHOTS), help='render only these shots')
    parser.add_argument('--assemble', action='store_true', help='assemble already rendered shots')
    args = parser.parse_args()
    Path('edit').mkdir(exist_ok=True)
    if not args.assemble:
        names = args.shots or SHOTS
        with ThreadPoolExecutor(max_workers=2) as pool:
            for _ in pool.map(render, ((name, SHOTS[name]) for name in names)):
                pass
    if args.shots and not args.assemble:
        return
    Path('edit/concat.txt').write_text(''.join(f"file '{name}.mp4'\n" for name in SHOTS))
    voice_track()
    target = 'loudnorm=I=-16.5:TP=-2:LRA=8'
    check = ffmpeg('-i', 'edit/narration.wav', '-af', target + ':print_format=json',
                   '-f', 'null', '-', stderr=subprocess.PIPE, text=True)
    measurements = json.loads(check.stderr[check.stderr.index('{'):check.stderr.rindex('}') + 1])
    normalize = (
        f'{target}:measured_I={measurements["input_i"]}:measured_TP={measurements["input_tp"]}'
        f':measured_LRA={measurements["input_lra"]}:measured_thresh={measurements["input_thresh"]}'
        f':offset={measurements["target_offset"]}:linear=true'
    )
    ffmpeg('-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'edit/concat.txt',
           '-i', 'edit/narration.wav', '-af', normalize, '-c:v', 'copy',
           '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart',
           'easycab.mp4')


if __name__ == '__main__':
    main()
