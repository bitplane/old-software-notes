#!/usr/bin/env python3
"""The surveyed ground for the film: a knob with a dip behind it, 20 m grid, metres. terrain.py OUT.xyz"""
import math, sys
def z(x, y):
    u = x + 0.25 * (y - 20)
    g = lambda c, s: math.exp(-((u - c) / s) ** 2)
    knob = 6.8 * g(165, 62) * (1 - ((y - 30) / 210) ** 2 * .55)
    dip = -4.6 * g(312, 58) * (1 + (y - 30) / 520)
    return 101.2 + .0045 * u - .007 * y + knob + dip + .15 * math.sin(x / 23) * math.cos(y / 31)
n = 0
with open(sys.argv[1], "w", newline="\r\n") as f:
    for i in range(-3, 26):
        for j in range(-6, 14):
            x, y = i * 20, j * 20
            f.write(f"{x:.1f} {y:.1f} {z(x, y):.2f}\n"); n += 1
print(n, [round(z(s, 0), 1) for s in range(0, 460, 20)])
