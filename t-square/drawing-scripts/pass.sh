# in the box: reopens every drawing not yet done, in runs of under 10 minutes
cd ~/work/t-square
for r in 1 2 3; do
  { cat run/prelude.py run/lib.py run/make.py; printf 'awake(1); s=TSq(speed=8)\ntry:\n'; sed 's/^/    /' run/rest.py; printf '    pass\nexcept Problem as e: print("PROBLEM",e); shot("problem")\nfinally: s.close(); awake(0)\n'; } > run/run.py
  timeout 590 python3 -B -u run/run.py
done
echo PASSDONE
