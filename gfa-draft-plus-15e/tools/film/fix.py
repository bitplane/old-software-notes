import sys, os
os.environ['TAKE']='r1'
src=open(os.path.dirname(os.path.abspath(__file__))+'/film.py').read().replace("def c10a():","def c10a(): pass\ndef old():")
sys.argv=['film.py','fix','99']; exec(compile(src,os.path.dirname(os.path.abspath(__file__))+'/film.py','exec'))
