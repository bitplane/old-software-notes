# fresh start, notice dismissed
J=$(cd "$(dirname "$0")" && pwd); cd ~/oldcad-data
bash $J/stop.sh; sleep 1
bash $J/start.sh 345 --amiga_model=A4000/040 --jit_compiler=1 --uae_cpu_speed=max
python3 $J/drive.py 345 sleep:${1:-6}
