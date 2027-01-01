#!/usr/bin/env python3
"""Inspect DynamicCAD 2.10 DRW records and an optional DBM sidecar as JSON."""

import argparse
import json
import math
from pathlib import Path
import re

COLUMN = r'\d+[.,;]?'
ROW = r'\d+[/^\]]?'
ANCHOR = rf'(?P<x>{COLUMN})(?P<row_fraction>[/^\]]?)'
COLUMN_FRACTION = {',': 0.25, '.': 0.5, ';': 0.75}
ROW_FRACTION = {'^': 0.25, '/': 0.5, ']': 0.75}
POINT = rf'({COLUMN}):({ROW})'

SEGMENT = re.compile(rf'{ANCHOR}(?P<code>[MNOP]?[LDE])(?P<end>{COLUMN}(?::{ROW})?|:{ROW})')
ARC = re.compile(rf'{ANCHOR}(?P<code>[MNOP]?R){POINT}R{POINT}')
LABEL = re.compile(rf'{ANCHOR}(?P<code>[AFJBGK])(?P<text>.*)')
REFERENCE = re.compile(rf'{ANCHOR}(?P<code>[MNOP]?[SP])(?P<reference>.+)')
STATE = re.compile(r'([NVC])(\d+)')

SETTINGS = (
    'paper_width', 'paper_height', 'grid_size', 'alpha_ratio', 'inches',
    'metric', 'third_line', 'pen_p', 'pen_m', 'pen_n', 'pen_o',
    'view_percent', 'plot_percent', 'view_row', 'view_column', 'grid_mask',
    'line_snap_hv', 'slash_letter_o', 'alpha_size', 'entry_level',
    *(f'draw_level_{n}' for n in range(1, 9)),
    *(f'search_level_{n}' for n in range(1, 9)),
    'hide_alphas', 'hide_symbols', 'hide_lines', 'isometric',
)


LINE_KIND = {'L': 'solid', 'D': 'dash_4', 'E': 'dash_2'}
JUSTIFY = {'A': ('horizontal', 'left'), 'F': ('horizontal', 'center'), 'J': ('horizontal', 'right'),
           'B': ('vertical', 'bottom'), 'G': ('vertical', 'center'), 'K': ('vertical', 'top')}


def signed(value):
    """Coordinates are 16-bit: 65533 means -3."""
    return value - 65536 if value >= 32768 else value


def axis(value, suffixes):
    if value[-1] in suffixes:
        return signed(int(value[:-1])) + suffixes[value[-1]]
    return signed(int(value))


def sweep(start, second, center):
    """An arc runs clockwise (on screen, rows downward) from its first point to its second."""
    def angle(p):
        return math.degrees(math.atan2(center[1] - p[1], p[0] - center[0])) % 360
    a, b = angle(start), angle(second)
    return {'radius': round(math.dist(start, center), 3), 'start_degrees': round(a, 1),
            'clockwise_degrees': round((a - b) % 360 or 360, 1)}


def point(x, y):
    return [axis(x, COLUMN_FRACTION), axis(y, ROW_FRACTION)]


def read_settings(path):
    lines = path.read_text(encoding='ascii').splitlines()
    if len(lines) < 43 or lines[0] != 'DynamicCAD init file' or lines[1]:
        raise ValueError(f'{path.name}: invalid DBM settings header or length')
    settings = {'paper': lines[2]}
    settings.update(zip(SETTINGS, map(int, lines[3:43]), strict=True))
    settings['tail'] = lines[43:]
    return settings


def read_records(path):
    data = path.read_bytes().decode('latin-1')
    row = None
    level = None
    section = 0
    pattern = None
    records = []
    for number, line in enumerate(data.split('\n'), 1):
        line = line.removesuffix('\r')
        if not line:
            continue
        record = {'line': number, 'section': section, 'raw': line}
        records.append(record)
        if line == 'END':
            record['kind'] = 'end'
            section += 1
            row = level = pattern = None
            continue
        if line.startswith('P') and len(line) > 1 and pattern is None:
            pattern = line[1:]
            record.update(kind='pattern_start', pattern=pattern)
            row = level = None
            continue
        if line == 'Q' and pattern is not None:
            record.update(kind='pattern_end', pattern=pattern)
            row = level = pattern = None
            continue
        if pattern is not None:
            record['pattern'] = pattern
        state = STATE.fullmatch(line)
        if state:
            code, value = state[1], int(state[2])
            record.update(kind={'N': 'row', 'V': 'level', 'C': 'text_setting'}[code],
                          value=value)
            if code == 'N':
                row = value
            if code == 'V':
                level = value
            continue
        segment = SEGMENT.fullmatch(line)
        arc = ARC.fullmatch(line)
        label = LABEL.fullmatch(line)
        reference = REFERENCE.fullmatch(line)
        match = segment or arc or label or reference
        if match is None or row is None:
            record['kind'] = 'unknown'
            continue
        anchor = point(match['x'], str(row) + match['row_fraction'])
        record.update(anchor=anchor, level=level, code=match['code'])
        if segment:
            col, _, end_row = segment['end'].partition(':')
            end = [axis(col, COLUMN_FRACTION) if col else anchor[0],
                   axis(end_row, ROW_FRACTION) if end_row else anchor[1]]
            record.update(kind='line', style=LINE_KIND[match['code'][-1]],
                          weight=match['code'][:-1] or 'P', end=end)
        elif arc:
            record.update(kind='arc', direction=point(arc[4], arc[5]),
                          center=point(arc[6], arc[7]))
            record.update(sweep(anchor, record['direction'], record['center']))
        elif label:
            direction, justify = JUSTIFY[match['code']]
            record.update(kind='text', text=label['text'], direction=direction, justify=justify)
        elif match['code'][-1] == 'S':
            record.update(kind='symbol', symbol=reference['reference'])
        else:
            name, *fields = reference['reference'].split('?')
            record.update(kind='pseudo', name=name, fields=fields)
    if section == 0:
        raise ValueError(f'{path.name}: missing DRW END record')
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('drawing', type=Path)
    parser.add_argument('--settings', type=Path, help='select the DBM sidecar explicitly')
    args = parser.parse_args()
    sidecar = args.settings or args.drawing.with_suffix('.dbm')
    if args.settings is None and not sidecar.is_file():
        upper = args.drawing.with_suffix('.DBM')
        sidecar = upper if upper.is_file() else None
    try:
        drawing = {
            'settings': read_settings(sidecar) if sidecar is not None else None,
            'records': read_records(args.drawing),
        }
    except (ValueError, OSError) as error:
        parser.exit(1, f'{error}\n')
    print(json.dumps(drawing, indent=2))


if __name__ == '__main__':
    main()
