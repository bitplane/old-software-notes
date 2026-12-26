"""Capture one shot and time its UI actions against the voice beats."""
import json
import subprocess
import sys
import time

from control import DISPLAY, WORK, screenshot
from scenes import step
from voice import beats, length, wav_path

def record(shot):
    capture = WORK / 'capture'
    capture.mkdir(exist_ok=True)
    video = capture / f'{shot}.mkv'
    if video.exists():
        raise SystemExit(f'Archive the previous take of shot {shot} before recording again.')
    script = [beat for beat in beats() if beat[0] == shot]
    if not script:
        raise SystemExit(f'Unknown shot {shot}')
    with (capture / f'{shot}.log').open('w') as log:
        ffmpeg = subprocess.Popen([
            'ffmpeg', '-hide_banner', '-loglevel', 'warning', '-f', 'x11grab',
            '-draw_mouse', '1', '-video_size', '1280x900', '-framerate', '30',
            '-i', DISPLAY, '-an', '-c:v', 'libx264', '-threads', '3',
            '-preset', 'ultrafast', '-qp', '12', '-pix_fmt', 'yuv444p', str(video)
        ], stdin=subprocess.PIPE, stderr=log)
        try:
            time.sleep(1.1)
            if ffmpeg.poll() is not None:
                raise RuntimeError(f'Capture exited, see {log.name}')
            start = time.monotonic()
            timeline = []
            for _, name, hold, _ in script:
                mark = time.monotonic()
                duration = length(wav_path(shot, name))
                print(f'{shot} {name} {mark-start:.2f}', flush=True)
                step(shot, name)
                action = time.monotonic() - mark
                span = max(action + .25, duration + hold)
                timeline.append(dict(name=name, start=mark-start, duration=span))
                time.sleep(max(0, span - action))
            (capture / f'{shot}.json').write_text(json.dumps(timeline, indent=2) + '\n')
            screenshot(capture / f'{shot}-end.png')
            time.sleep(.5)
        finally:
            if ffmpeg.poll() is None:
                ffmpeg.communicate(b'q', timeout=12)
        if ffmpeg.returncode:
            raise SystemExit(f'Capture failed, see {log.name}')

if __name__ == '__main__':
    for shot in sys.argv[1:]:
        record(shot)
