# check.sh - contact sheet (a still every 5 s), freeze, loudness and length of the film; inside tools/box
cd "$FILM_WORK"; F=landscape-3d-btw.mp4
nice ffmpeg -v error -y -i $F -vf "select='not(mod(n\,150))',scale=384:216,tile=5x11" -frames:v 1 shots/final.png
nice ffmpeg -hide_banner -nostats -i $F -vf freezedetect=n=0.001:d=4 -af silencedetect=n=-45dB:d=4.5,ebur128=peak=true -f null - 2>&1 | grep -E 'freeze_|silence_|I:|Peak:|LRA:' | tail -20
ffprobe -v error -show_entries stream=codec_type,duration,width,height,r_frame_rate -of csv=p=0 $F
