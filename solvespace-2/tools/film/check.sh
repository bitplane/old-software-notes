#!/bin/bash
# check.sh FILM.mp4 SHEET.png - stills, standing pictures, quiet stretches, loudness, lengths
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of compact "$1"
echo "--- still longer than 4 s"; ffmpeg -nostdin -hide_banner -nostats -i "$1" -vf freezedetect=n=0.001:d=4 -an -f null - 2>&1 | grep -E "freeze_(start|duration)"
echo "--- quiet longer than 5 s"; ffmpeg -nostdin -hide_banner -nostats -i "$1" -vn -af silencedetect=n=-40dB:d=5 -f null - 2>&1 | grep -E "silence_(start|end)"
echo "--- loudness"; ffmpeg -nostdin -hide_banner -nostats -i "$1" -vn -af ebur128=peak=true -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E "I:|Peak:"
ffmpeg -nostdin -v error -y -i "$1" -vf "fps=1/5,scale=384:216,tile=5x12:padding=4:color=white" -frames:v 1 "$2"
