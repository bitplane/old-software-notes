J=$(cd "$(dirname "$0")" && pwd); . $J/lib2.sh
p e0 808,565,1
p e1 130,300,1
p e2 145,300,1
p e3 130,300,1
p e4 200,130,1
p e5 350,130,1
p e6 420,300,1
p e7 420,300,3
sleep 5; s e8
del e
p f0 841,565,1
p f1 120,280,1
p f2 150,320,1
p f3 135,300,1
p f4 250,120,1
p f5 420,250,1
p f6 420,250,3
sleep 5; s f7
bars be e0a e1a e2a e3a e7a e8 eda ed eea f0a f1a f2a f3a f6a f7
sheet sd e8 ed ee f2 f4 f7
