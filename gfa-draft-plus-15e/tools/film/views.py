"""Zoom views: left, top and width in Atari pixels (always 16:9); and for each cue the views with the moment (0 to 1) they start."""
VIEWS = dict(full=(-36, 0, 711), drawing=(12, 40, 604), status=(60, 145, 450), sheet=(-2, 29, 620))
F, D, S = [(0, 'full')], [(0, 'drawing')], [(0, 'sheet')]     # 'sheet' once the title is on: nothing of the drawing is cut
PLAN = {
    '01a': S, '01b': S, '01c': F, '02a': F, '02b': F, '02c': [(0, 'status')], '03a': F, '03b': [(0, 'full'), (.35, 'drawing')], '04a': F,
    '04b': D, '04c': D, '05a': D, '05b': D, '05c': D, '06a': D, '06b': D, '06c': D, '07a': D, '07b': D,
    '08a': F, '08b': D, '09a': F, '09b': [(0, 'full'), (.6, 'drawing')], '09c': D, '09d': D,
    '10a': [(0, 'full')], '10b': [(0, 'full'), (.45, 'drawing')], '10c': D, '10d': D, '10e': D,
    '11a': F, '11b': S, '11c': F, '12a': F, '12b': F, '12c': F, '13a': S, '13b': [(0, 'sheet'), (.6, 'full')]}
