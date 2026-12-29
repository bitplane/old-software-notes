#!/usr/bin/env python3
"""After edit.py: a short breath after every line, a closer look in the introduction, and the finished
3D view held at the end.  finish.py WORK OUT.mp4"""
import json, re, subprocess, sys, wave
W, OUT = sys.argv[1], sys.argv[2]
FPS, PAD, END = 30, 9, 135          # frames
M = json.load(open(W + '/marks.json'))
src = wave.open(W + '/narration.wav'); rate = src.getframerate(); pcm = src.readframes(src.getnframes())
parts, labels, audio = [], [], bytearray()
for k, (sid, start, dur) in enumerate(M):
    a, b = round(start * FPS), round((start + dur) * FPS)
    zoom = ',crop=1200:676:0:0,scale=1920:1080:flags=bicubic' if sid == '02' else ''
    piece = f'[2:v]trim=end_frame={b - a},' if sid == '17' else f'[3:v]trim=end_frame={b - a},' if sid == '01' else f'[0:v]trim=start_frame={a}:end_frame={b},'
    parts.append(piece + f'setpts=PTS-STARTPTS{zoom},setsar=1,tpad=stop_mode=clone:stop={PAD}[v{k}]')
    labels.append(f'[v{k}]')
    audio += pcm[2 * (a * rate // FPS):2 * (b * rate // FPS)] + bytes(2 * (PAD * rate // FPS))
a = round((M[0][1] + M[0][2]) * FPS) - 1
parts.append(f'[4:v]trim=start_frame={a}:end_frame={a + 1},setpts=PTS-STARTPTS,setsar=1,tpad=stop_mode=clone:stop={END - 1},'
             f'fade=t=out:st={(END - 24) / FPS}:d=0.8[end]')
audio += bytes(2 * (END * rate // FPS))
with wave.open(W + '/narration-final.wav', 'wb') as o:
    o.setparams((1, 2, rate, 0, 'NONE', '')); o.writeframes(bytes(audio))
graph = ';'.join(parts) + ';' + ''.join(labels) + f'[end]concat=n={len(M) + 1}:v=1:a=0[v]'
def meter(p):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-vn', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.findall(r'\bI:\s+([-\d.]+) LUFS', e)[-1])
gain = -16.6 - meter(W + '/narration-final.wav')
subprocess.run(['nice', '-n', '10', 'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-threads', '2', '-i', W + '/video.mp4',
    '-i', W + '/narration-final.wav', '-i', W + '/video_17.mp4', '-i', W + '/video_01.mp4', '-i', W + '/video_01.mp4', '-filter_complex', graph, '-map', '[v]', '-map', '1:a', '-r', str(FPS),
    '-c:v', 'libx264', '-threads', '4', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p',
    '-af', f'volume={gain:.2f}dB,alimiter=limit=0.84:level=0', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000',
    '-movflags', '+faststart', OUT], check=True)
