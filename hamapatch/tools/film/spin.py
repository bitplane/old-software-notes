#!/usr/bin/env python3
"""Turn the shaded model with the right button, a still every few pixels, for the two ends of the film."""
import os, sys, time
sys.argv = sys.argv[:1]; W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W + '/scripts')
import rec
rec.SIZE[:] = [1920, 1080]; rec.real(330, 800); time.sleep(.3); rec.x('mousedown', 3); time.sleep(.3)
for i in range(211):
    rec.real(330 + 5 * i, 800); time.sleep(.12)
    rec.png(W + '/take/spin%03d.png' % i, rec.grab())
rec.x('mouseup', 3)
