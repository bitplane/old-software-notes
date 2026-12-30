#!/usr/bin/env python3
"""do.py 'move(100,100)' 'click()' ... : run st.py calls, then save shots/now.png"""
import sys; sys.path.insert(0, sys.path[0])
import st
for a in sys.argv[1:]: exec(a, vars(st))
st.pause(0.4); st.shot('now')
