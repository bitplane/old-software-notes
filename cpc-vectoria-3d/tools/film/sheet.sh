# sheet.sh FILM.mp4 OUTDIR : a still every 5 s
mkdir -p $2; rm -f $2/s_*.jpg; ffmpeg -y -loglevel error -i $1 -vf "fps=1/5,scale=480:-1" $2/s_%03d.jpg; montage -label %f $2/s_*.jpg -tile 6x -geometry +3+3 $2/sheet.jpg
