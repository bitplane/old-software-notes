# the ninepin: distance from the axis, height (both as Volumes shows them)
PTS = [(0,-170),(24,-170),(40,-134),(54,-84),(50,-40),(40,0),(24,40),(20,60),(22,90),(30,124),(28,150),(18,166),(0,170)]
def moves(a, b):
    """key presses from a to b: (dir, shift, count)"""
    out = []
    for d, big, small in ((b[0]-a[0], 10, 1), (b[1]-a[1], 20, 2)):
        k = ('R', 'L') if big == 10 else ('U', 'D')
        k = k[0] if d > 0 else k[1]
        n, r = divmod(abs(d), big)
        if n: out.append((k, 1, n))
        if r: out.append((k, 0, r // small))
    return out
def point(a, b, gap=6):
    return ['A %s %d %d %d' % (k, s, n, gap) for k, s, n in moves(a, b)] + ['W .4', 'SPACE', 'W .4']
