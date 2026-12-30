#!/usr/bin/env python3
# gen.py TAKE OUT: write the MAME step list for take 1 or 2 from film.py
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import film
open(sys.argv[2], 'w').write(chr(10).join(film.steps(int(sys.argv[1]))) + chr(10))
