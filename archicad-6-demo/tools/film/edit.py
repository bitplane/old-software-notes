#!/usr/bin/env python3
"""Synthesise the narration and cut the recorded X11 stream to the timeline."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import shutil
import subprocess as sp
import sys
import wave

sys.dont_write_bytecode = True
from replay import read_timeline


def run(*command):
    sp.run(command, check=True)


def narrate(scenes, work, speak):
    cues = []
    offset = 0.0
    for scene in scenes:
        starts = [(seconds, action[4:]) for seconds, action in scene.events if action.startswith('say ')]
        for index, (seconds, words) in enumerate(starts):
            until = starts[index + 1][0] if index + 1 < len(starts) else scene.length
            cues.append((offset + seconds, until - seconds, words))
        offset += scene.length

    def speak_line(item):
        index, (at, available, words) = item
        path = work / f'line-{index:02}.wav'
        cache = path.with_suffix('.txt')
        if not path.exists() or not cache.exists() or cache.read_text() != words:
            run(str(speak), str(path), words)
            cache.write_text(words)
        return at, available, path

    track = bytearray(round(offset * 22050) * 2)
    overruns = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        for at, available, path in pool.map(speak_line, enumerate(cues)):
            with wave.open(str(path)) as voice:
                if (voice.getframerate(), voice.getnchannels(), voice.getsampwidth()) != (22050, 1, 2):
                    raise ValueError(f'Unexpected voice format for {path}')
                duration = voice.getnframes() / 22050
                if duration > available:
                    overruns.append(f'{path.name} needs {duration:.2f}s, only {available:.2f}s available')
                    continue
                data = voice.readframes(voice.getnframes())
                sample = round(at * 22050) * 2
                track[sample:sample + len(data)] = data
    if overruns:
        raise ValueError('\n'.join(overruns))
    with wave.open(str(work / 'narration.wav'), 'wb') as voice:
        voice.setparams((1, 2, 22050, 0, 'NONE', 'not compressed'))
        voice.writeframes(track)


def edit_scenes(scenes, source, work, lead, pickups):
    offset = lead
    files = []
    for index, scene in enumerate(scenes):
        if scene.name in pickups:
            source, offset = pickups[scene.name]
        path = work / f'scene-{index:02}.mp4'
        files.append(path.name)
        crop = '' if scene.crop == 'full' else f'crop={scene.crop},'
        print(f'{scene.name}: {offset:.2f}s for {scene.length:g}s', flush=True)
        run('ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
            '-ss', f'{offset:.3f}', '-i', str(source), '-t', f'{scene.length:.3f}',
            '-vf', crop + 'scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,'
            'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x17212c,setsar=1,fps=30:start_time=0',
            '-an', '-c:v', 'libx264', '-threads', '4', '-preset', 'fast', '-crf', '16',
            '-pix_fmt', 'yuv420p', str(path))
        offset += scene.length
    (work / 'scenes.txt').write_text(''.join(f"file '{name}'\n" for name in files))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('timeline', type=Path)
    parser.add_argument('capture', type=Path)
    parser.add_argument('speak', type=Path)
    parser.add_argument('work', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--lead', type=float, default=0.8)
    parser.add_argument('--pickup', nargs=3, action='append', default=[],
                        metavar=('SCENE', 'CAPTURE', 'LEAD'))
    parser.add_argument('--audio-only', action='store_true')
    parser.add_argument('--reuse-audio', action='store_true')
    args = parser.parse_args()
    args.work.mkdir(exist_ok=True, parents=True)
    scenes = read_timeline(args.timeline)
    if not args.reuse_audio:
        narrate(scenes, args.work, args.speak)
    if args.audio_only:
        return
    if not shutil.which('ffmpeg'):
        parser.error('ffmpeg is required')
    names = {scene.name for scene in scenes}
    pickups = {}
    for name, path, lead in args.pickup:
        if name not in names or name in pickups:
            parser.error(f'Unknown or repeated pickup scene: {name}')
        pickups[name] = (Path(path), float(lead))
    edit_scenes(scenes, args.capture, args.work, args.lead, pickups)
    run('ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-f', 'concat', '-safe', '1', '-i', str(args.work / 'scenes.txt'),
        '-i', str(args.work / 'narration.wav'), '-map', '0:v', '-map', '1:a',
        '-c:v', 'copy', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=8',
        '-ar', '48000', '-c:a', 'aac', '-b:a', '160k',
        '-movflags', '+faststart', str(args.output))


if __name__ == '__main__':
    main()
