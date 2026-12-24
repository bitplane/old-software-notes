cd ~/tmp/pv-elite-learn; export W=175
for g in "headhemi cones toricone flanges skirt nozzles" "lying angles platang saddles rings legs" "lugs platform inside covers loads fixed" "headnoz conenoz metals title nozzmm nozzsi" "settings cylstand"; do
 ./up 'cd pvdemo;set pvelite=c:\pvdemo;demo'; sleep 4
 (cat run/ref.py; for n in $g; do echo "ref('$n')"; done) | timeout 185 ./py 4
done; ./r 'ls c/PVDEMO/*.PCX'
