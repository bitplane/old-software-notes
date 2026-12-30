"""The Windows arrow: its shape (also drawn over the stills in the edit) and where it is on a screendump."""
import numpy as np

ARROW = """X
XX
X.X
X..X
X...X
X....X
X.....X
X......X
X.......X
X........X
X.....XXXXX
X..X..X
X.X X..X
XX  X..X
X    X..X
     X..X
      X..X
      X..X
       XX""".split('\n')


def find(im):
    g = np.asarray(im.convert('RGB'), dtype=np.int16).sum(axis=2)
    H, Wd = g.shape
    ok = np.ones((H - 19, Wd - 12), dtype=bool)
    for dy, row in enumerate(ARROW[:14]):
        for dx, c in enumerate(row):
            if c == ' ':
                continue
            part = g[dy:dy + H - 19, dx:dx + Wd - 12]
            ok &= (part < 60) if c == 'X' else (part > 720)
    ys, xs = np.nonzero(ok)
    return list(zip(xs.tolist(), ys.tolist()))
