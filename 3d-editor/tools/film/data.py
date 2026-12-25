"""data.py - the whole film once, with the two scenes on the way saved for the test data"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film,f
film.start()
for n in 'A B C D E1 E2 F1 F2 F3 F3s G1 G2 H1 H2 I1 I1s J1 J1b J1c J2 K0 K'.split(): getattr(film,n)(); print(n,flush=True)
