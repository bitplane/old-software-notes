#!/usr/bin/env python3
"""Assemble recorded LandDesigner scenes from an edit list.

Each edit-list entry gives a source, an in-point, a duration, a voice cue,
spoken text, and optionally an x, y, width, height crop in source pixels.
The work directory holds the source recordings and receives the intermediates.
"""
import argparse
import json
from pathlib import Path
import subprocess
import wave


def run(*args):
    subprocess.run(args, check=True)


def duration(path):
    with wave.open(str(path), 'rb') as voice:
        return voice.getnframes() / voice.getframerate()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('edit_list', type=Path)
    parser.add_argument('work', type=Path)
    parser.add_argument('speak', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    scenes = json.loads(args.edit_list.read_text())
    work = args.work.resolve()
    render = work / 'render'
    render.mkdir(exist_ok=True)
    clips = []

    for number, scene in enumerate(scenes, 1):
        voice = render / f'{number:02}.wav'
        clip = render / f'{number:02}.mkv'
        length = scene['duration']
        cue = scene.get('voice_cue', 0.35)
        if scene.get('narration'):
            run(args.speak.resolve(), voice, scene['narration'])
        else:
            with wave.open(str(voice), 'wb') as silence:
                silence.setparams((1, 2, 48000, 0, 'NONE', ''))
                silence.writeframes(bytes(9600))
        if cue + duration(voice) > length:
            raise ValueError(f'Scene {number} cuts off the narration')

        crop = ''
        if 'crop' in scene:
            x, y, width, height = scene['crop']
            crop = f'crop={width}:{height}:{x}:{y},'
        picture = (
            f'{crop}scale=1920:1080:force_original_aspect_ratio=decrease:'
            'force_divisible_by=2:flags=bicubic,'
            'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x171b1b,setsar=1,fps=30'
        )
        sound = f'aformat=sample_rates=48000:channel_layouts=mono,adelay={round(cue * 1000)},apad'
        run('ffmpeg', '-nostdin', '-v', 'error', '-y',
            '-ss', str(scene.get('start', 0)), '-i', work / scene['source'], '-i', voice,
            '-t', str(length), '-map', '0:v:0', '-map', '1:a:0', '-vf', picture, '-af', sound,
            '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p',
            '-threads', '4', '-c:a', 'pcm_s16le', clip)
        clips.append(f"file '{clip.name}'\n")

    listing = render / 'clips.txt'
    listing.write_text(''.join(clips))
    run('ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '1', '-i', listing,
        '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=7',
        '-c:a', 'aac', '-ar', '48000', '-b:a', '160k', '-movflags', '+faststart', args.output.resolve())


if __name__ == '__main__':
    main()
