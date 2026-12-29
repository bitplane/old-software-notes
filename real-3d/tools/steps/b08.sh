J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p k7 450,320,1
p k8 450,320,1
p k9 470,320,1
p k10 470,320,3
sleep 5; s k11
del z
p l1 875,600,1
p l2 298,120,1
p l3 298,330,1
p l4 340,140,1
p l5 400,230,1
p l6 340,300,1
p l7 340,300,3
sleep 6; s l8
rep r08 k7a k8a k9a k10a k11 zda l1a l2a l3a l4a l5a l7a l8 -- k11 l1 l3 l4 l5 l8
