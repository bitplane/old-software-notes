# prac.sh FILE - a practice piece at hand speed, with the time of each step
cd ~/tmp/cadstd-lite-learn; scp -q -o ClearAllForwardings=yes $1 EMU_HOST:tmp/cadstd-lite-learn/
ssh -o ClearAllForwardings=yes EMU_HOST "cd ~/tmp/cadstd-lite-learn; PACE=1 python3 ui.py -f $1"
for n in $(sed -n 's/^shot \([^ ]*\).*/\1/p' $1); do scp -q -o ClearAllForwardings=yes EMU_HOST:tmp/cadstd-lite-learn/shots/$n.png shots/; done
