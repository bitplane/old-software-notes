# tools/box bash WORK/scripts/go.sh FAST   (1 rehearses): fresh disks, fresh VICE, boot to a new document, run the film script
W=$(cd "$(dirname "$0")/.." && pwd); cd $W; $W/scripts/do q 5 <<<'STOP=1' >/dev/null; sleep 3
bash $W/scripts/start.sh
{ cat $W/scripts/boot.py; } | $W/scripts/do boot 150
echo "FAST=$1
exec(open(W+'/scripts/film.py').read())" | $W/scripts/do film 540
