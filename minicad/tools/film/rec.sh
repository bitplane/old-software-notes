# rec.sh N: a fresh program, then the whole script, recorded into take/N
cd $(dirname $0); bash up.sh > go.log 2>&1
rm -f shots/a_*.png
REC=take/$1 timeout 1500 python3 film.py open_ scale grid layer thick walls trouble window place floor bench roof pan bus sight set3d heights look_ shaded iso >> go.log 2>&1
echo done $? >> go.log
