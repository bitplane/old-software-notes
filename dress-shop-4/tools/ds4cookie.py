#!/usr/bin/env python3
"""Read the measurement sets Dress Shop 4 (Lite) saves in an Internet Explorer cookie file.

    python3 ds4cookie.py FILE...          every set, shown boxes only
    python3 ds4cookie.py -a FILE...       all 56 slots, hidden ones too
    python3 ds4cookie.py -j FILE...       JSON

The layout is described in ../format.md.
"""
import datetime, json, sys

# slot 3..57 of a record, in order (MeasureName[2..56] in MeasureQuick.htm)
NAMES = [
    'Ribbing', 'Neck Circumference', 'Shoulder Length', 'Shoulder Slope Front',
    'Shoulder Slope Back', 'Across Shoulder Front', 'Across Shoulder Back', 'Across Chest',
    'Across Back', 'Full Length Front', 'Full Length Back', 'Center Length Front',
    'Center Length Back', 'Bust Front', 'Bust Back', 'Bust Depth', 'High Bust', 'Bust Radius',
    'Under Bust Front', 'Bust Span', 'Side Length', 'Waist Front', 'Waist Back',
    'Armhole Depth', 'Overarm Length', 'Bicep', 'Forearm Circumference', 'Elbow Straight',
    'Elbow Bent', 'Wrist', 'Around Hand', 'Abdomen Depth', 'Elbow Depth', 'Abdomen Front',
    'Abdomen Back', 'Hip Front', 'Hip Back', 'Crotch Length Front', 'Crotch Length Back',
    'Inseam', 'Floor to Waist Side', 'Floor to Waist Front', 'Floor to Waist Back',
    'Floor to Hip', 'Floor to Knee', 'Floor to Ankle', 'Floor to Hem', 'Upper Thigh',
    'Mid Thigh', 'Knee Straight', 'Knee Bent', 'Calf', 'Ankle', 'Ankle/Heel', 'Height']

# the boxes the Quick Fit page shows: slot -> its label there
SHOWN = {
    5: 'Shoulder Length', 6: 'Shoulder Slope Front', 7: 'Shoulder Slope Back',
    8: 'Across Shoulder Front', 9: 'Across Shoulder Back', 12: 'Full Length Front',
    13: 'Full Length Back', 16: 'Bust Front', 17: 'Bust Back', 18: 'Bust Depth', 19: 'High Bust',
    22: 'Bust Span', 23: 'Side Length', 24: 'Waist Total', 27: 'Overarm Length', 28: 'Bicep',
    32: 'Wrist', 36: 'Abdomen Total', 38: 'Hip Total', 40: 'Crotch Length', 42: 'Inseam',
    43: 'Floor to Waist Side', 44: 'Floor to Waist Front', 45: 'Floor to Waist Back',
    46: 'Floor to Hip', 56: 'Ankle/Heel'}


def number(text):
    """'17.75', '16 7/8' or '7/8' as a float; None if it is not a number (e.g. 'NaN')."""
    try:
        total = 0.0
        for part in text.replace('"', '').split():
            top, slash, bottom = part.partition('/')
            total += float(top) / float(bottom) if slash else float(top)
        return total if total == total else None
    except (ValueError, ZeroDivisionError):
        return None


def filetime(low, high):
    return datetime.datetime(1601, 1, 1) + datetime.timedelta(microseconds=((high << 32) | low) // 10)


def cookies(data):
    """The cookies of an IE cookie file: nine lines each, the ninth a lone '*'."""
    lines = data.decode('cp1252').split('\n')
    out = {}
    for i in range(0, len(lines) - 8, 9):
        name, value, where, flags, elo, ehi, clo, chi, star = (x.rstrip('\r') for x in lines[i:i + 9])
        if star != '*':
            raise ValueError('not an IE cookie file (line %d)' % (i + 9))
        out[name] = {'value': value, 'where': where, 'expires': filetime(int(elo), int(ehi)),
                     'written': filetime(int(clo), int(chi))}
    return out


def records(value):
    """The sets in the value of the 'Records' cookie: a list of dicts."""
    out = []
    for chunk in value.split(',')[1:]:          # the first piece is always empty
        f = chunk.split(':')
        if f and f[-1] == '':
            f.pop()
        s = {'damaged': len(f) != 59, 'fields': len(f)}
        f += [''] * (59 - len(f))
        s.update(units=f[0].rstrip('.'), name=f[1], type=f[2], modified=f[58],
                 slots={i: (NAMES[i - 3], f[i]) for i in range(3, 58)})
        out.append(s)
    return out


def main(args):
    everything = '-a' in args
    as_json = '-j' in args
    for path in (a for a in args if not a.startswith('-')):
        with open(path, 'rb') as fh:
            jar = cookies(fh.read())
        rec = jar.get('Records')
        sets = records(rec['value']) if rec else []
        if as_json:
            print(json.dumps({'file': path, 'sets': sets,
                              'other': {k: v['value'] for k, v in jar.items() if k != 'Records'},
                              'expires': rec and rec['expires'].isoformat()}, indent=1))
            continue
        print(path)
        if rec:
            print('  %d set(s), folder %s, saved %s, expires %s' % (
                len(sets), rec['where'], rec['written'].date(), rec['expires'].date()))
        for k, v in jar.items():
            if k != 'Records':
                print('  %s = %s' % (k, v['value']))
        for n, s in enumerate(sets, 1):
            print('  set %d: "%s", units %s, type %s, last modified %s%s' % (
                n, s['name'], s['units'], s['type'], s['modified'],
                '  DAMAGED: %d fields, not 59' % s['fields'] if s['damaged'] else ''))
            for i, (name, text) in s['slots'].items():
                if everything or i in SHOWN:
                    label = SHOWN.get(i, name + ' (hidden)')
                    value = number(text)
                    print('    %2d %-32s %-10s %s' % (
                        i, label, text, '' if value is None or '/' not in text else '= %g' % value))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
