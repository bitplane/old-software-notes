#!/usr/bin/env python3
"""Build the 1080p film from recorded takes and the workshop narration."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

FILM = Path(__file__).resolve().parent.parent
WORKSHOP = FILM.parents[3]
NARRATOR = WORKSHOP / 'shared/voice/speak'


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *map(str, args)],
                   check=True)


def narration(beat, work):
    name = beat['name']
    phrases = beat.get('speech', [[beat.get('voice_at', 0.75), beat['voice']]])
    if ' '.join(phrase for _, phrase in phrases) != beat['voice']:
        raise ValueError(f'The timed narration for {name} differs from the script')
    signature = json.dumps(phrases)
    wav = work / f'{name}.wav'
    source = wav.with_suffix('.txt')
    if wav.exists() and source.exists() and source.read_text() == signature:
        return wav

    with TemporaryDirectory(dir=work) as temporary:
        part = Path(temporary) / 'phrase.wav'
        with wave.open(str(wav), 'wb') as output:
            written = 0
            for at, phrase in phrases:
                subprocess.run([NARRATOR, part, phrase], check=True)
                with wave.open(str(part)) as recording:
                    rate = recording.getframerate()
                    frame_size = recording.getnchannels() * recording.getsampwidth()
                    start = round(at * rate)
                    end = start + recording.getnframes()
                    if start < written or end > rate * (beat['seconds'] - 0.2):
                        raise ValueError(f'A spoken phrase in {name} overruns at {at} s')
                    if not written:
                        output.setparams(recording.getparams())
                    output.writeframes(b'\0' * ((start - written) * frame_size))
                    output.writeframes(recording.readframes(recording.getnframes()))
                    written = end
    source.write_text(signature)
    return wav


def main():
    cue_file = FILM / 'plan/cues.json'
    beats = json.loads(cue_file.read_text())
    work = Path(sys.argv[2]).resolve()
    work.mkdir(parents=True, exist_ok=True)
    if sys.argv[1] == '--narrate':
        for beat in beats:
            narration(beat, work)
        return
    takes = Path(sys.argv[1]).resolve()
    clips = []
    for beat in beats:
        name = beat['name']
        seconds = beat['seconds']
        wav = narration(beat, work)
        crop = ':'.join(map(str, beat.get('crop', [1024, 768, 0, 0])))
        aim = 'scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos'
        canvas = 'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x161b20,setsar=1,fps=30'
        clip = work / f'{name}.mp4'
        take = takes / f'{name}.mp4'
        newest_input = max(path.stat().st_mtime_ns for path in (take, wav, cue_file, Path(__file__)))
        if not clip.exists() or clip.stat().st_mtime_ns < newest_input:
            staged = clip.with_suffix('.render.mp4')
            ffmpeg('-i', take, '-i', wav, '-t', seconds,
                   '-vf', f'crop={crop},{aim},{canvas}', '-af', 'apad',
                   '-ar', '48000', '-c:a', 'alac', '-c:v', 'libx264', '-threads', '4',
                   '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', staged)
            staged.replace(clip)
        clips.append(clip.name)
    listing = work / 'concat.txt'
    listing.write_text(''.join(f"file '{clip}'\n" for clip in clips))
    with TemporaryDirectory(dir=FILM) as temporary:
        staged = Path(temporary) / 'terramodel.mp4'
        ffmpeg('-f', 'concat', '-safe', '0', '-i', listing, '-c:v', 'copy',
               '-af', 'loudnorm=I=-16:TP=-1.5:LRA=8', '-ar', '48000',
               '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', staged)
        staged.replace(FILM / 'terramodel.mp4')


if __name__ == '__main__':
    main()
