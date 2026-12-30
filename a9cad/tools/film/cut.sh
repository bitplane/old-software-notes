#!/usr/bin/env bash
# Use the uninterrupted drafting take through Save As and a fresh view after Regen.
set -euo pipefail
work=${1:?work folder}
take=${2:?main capture}
closing=${3:?closing capture}
opening=${4:?finished drawing screenshot}
out=${5:?output MP4}
ffmpeg -hide_banner -loglevel warning -y -filter_complex_threads 2 \
    -loop 1 -framerate 30 -t 12 -i "$opening" \
    -ss 12.5 -t 316.133 -i "$take" \
    -ss 0.5 -i "$closing" \
    -i "$work/narration/narration.wav" \
    -filter_complex "
        [0:v]crop=768:432:104:88,scale=1920:1080:flags=lanczos,setsar=1[opening];
        [1:v]fps=30,scale=1920:1080:flags=lanczos,setsar=1[working];
        [2:v]fps=30,crop=768:432:104:88,scale=1920:1080:flags=lanczos,setsar=1,
        tpad=stop_mode=clone:stop_duration=1,trim=duration=20.367,setpts=PTS-STARTPTS[closeup];
        [opening][working][closeup]concat=n=3:v=1:a=0[film]
    " -map '[film]' -map 3:a \
    -af 'apad,loudnorm=I=-16.5:TP=-1.5:LRA=7' \
    -t 348.5 -c:v libx264 -threads 4 -preset veryfast -crf 17 -pix_fmt yuv420p \
    -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$out"
