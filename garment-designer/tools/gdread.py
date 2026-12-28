#!/usr/bin/env python3
"""Read Garment Designer (Cochenille Design Studio) files that start with "GS000000".

    gdread.py FILE...          sloper lists (Custom Sizes, Standard ... Sizes) and documents (.gds, .gst)
    gdread.py --text FILE...   the decoded text as it is

Reads only. Standard library. See ../format.md.
"""
import sys

MAGIC = b"GS000000"
KEY_A = (113, 37, 53, 173, 7, 67, 23)
KEY_B = (13, 127, 41, 107, 19, 179, 97, 199, 43, 163, 131, 11, 149)


def decode(data):
    """Return the plain bytes of a whole file."""
    if data[:8] != MAGIC:
        raise ValueError("does not start with GS000000")
    prev, out = 0xC7, bytearray()
    for i, c in enumerate(data[8:]):
        x = (c * 19) & 255                       # 19 is the inverse of 27 modulo 256
        k = KEY_A[i % len(KEY_A)] * KEY_B[i % len(KEY_B)]
        out.append((x - k - prev) & 255)
        prev = x
    return bytes(out)


# column: label, for the measurements of the sloper dialog (column 0 is the name)
SIMPLE = [(1, "Full Chest Circumference"), (2, "Waist Circumference"), (3, "Full Hip Circumference"),
          (8, "Shoulder Width"), (4, "Shoulder Seam Length"), (5, "Shoulder Depth"),
          (7, "Back-Waist Length"), (15, "Waist to Full Hip Length"), (9, "Arm Length"),
          (6, "Armhole Depth"), (10, "Upper Arm Circumference"), (11, "Wrist Circumference")]
REFINED = [SIMPLE[0], SIMPLE[1], SIMPLE[2], (16, "High Hip Circumference"), (8, "Shoulder Width"),
           (17, "Upper Chest Width"), (4, "Shoulder Seam Length"), (5, "Shoulder Depth"),
           (18, "High Shoulder to Bust"), (19, "Bust Span"), (7, "Back-Waist Length"),
           (15, "Waist to Full Hip Length"), (20, "Waist to High Hip Length"), (21, "Waist to Knee Length"),
           (9, "Arm Length"), (6, "Armhole Depth"), (10, "Upper Arm Circumference"),
           (11, "Wrist Circumference")]
# total/average column: (name of the pair, column of front or left, column of back or right)
PAIRS = {1: ("F/B", 22, 28), 2: ("F/B", 23, 29), 3: ("F/B", 24, 30), 16: ("F/B", 25, 31),
         17: ("F/B", 26, 32), 8: ("F/B", 27, 33), 4: ("L/R", 34, 37), 5: ("L/R", 35, 38),
         18: ("L/R", 36, 39)}
OPTIONAL = {16, 17, 18, 19, 20, 21}


def value(field):
    """'dn35' -> (35.0, box_off=True, no_pair=True)"""
    s = field.strip()
    off = s.startswith("d")
    s = s[1:] if off else s
    nopair = s.startswith("n")
    s = s[1:] if nopair else s
    return float(s), off, nopair


def shown(x):
    """Inches as the program's fractional display writes them."""
    n = x * 16
    if n != int(n):
        return "%g" % x
    whole, part = divmod(int(n), 16)
    den = 16
    while part and part % 2 == 0:
        part, den = part // 2, den // 2
    if not part:
        return str(whole)
    return ("%d-%d/%d" % (whole, part, den)) if whole else "%d/%d" % (part, den)


def print_sloper(row, out=print):
    name = row[0]
    refined = len(row) >= 42 and row[40] == "1"
    out('  sloper "%s": %s' % (name, "Refined Fit" if refined else "Simple Fit"))
    for col, label in (REFINED if refined else SIMPLE):
        x, off, nopair = value(row[col])
        if off:
            if x:
                out("    %-26s (box off; kept: %s)" % (label, shown(x)))
            continue
        text = shown(x)
        if refined and col in PAIRS and len(row) >= 42:
            kind, a, b = PAIRS[col]
            va, vb = value(row[a])[0], value(row[b])[0]
            if not nopair:
                text += "   %s %s / %s" % (kind, shown(va), shown(vb))
            elif va or vb:
                text += "   (%s box off; kept: %s / %s)" % (kind, shown(va), shown(vb))
        out("    %-26s %s" % (label, text))
    out("    not in any dialog:         BSW %s  AIW %s  BDW %s" % tuple(shown(value(row[c])[0]) for c in (12, 13, 14)))
    if refined:
        out("    unused measurements:       %s" % ("shown" if row[41] == "1" else "hidden"))


def print_document(lines, out=print):
    out("  document, format %s" % lines[1])
    out("  written by: %s / %s / %s" % (lines[4], lines[5], lines[6]))
    print_sloper(lines[2].split("\t"), out)
    if "BEGIN STYLES" in lines:
        i = lines.index("BEGIN STYLES") + 1
        styles = []
        while i + 1 < len(lines) and lines[i] != "END":
            styles.append("%s %s" % (lines[i], lines[i + 1]))
            i += 2
        out("  styles (%d):" % len(styles))
        for s in styles:
            out("    " + s)
    out("  further sections: " + ", ".join(l.lstrip("~") for l in lines if l.startswith("~~~~~")))


def main(argv):
    raw = "--text" in argv
    for path in [a for a in argv if a != "--text"]:
        with open(path, "rb") as f:
            data = f.read()
        print("%s (%d bytes)" % (path, len(data)))
        try:
            text = decode(data).decode("cp1252", "replace")
            if raw:
                sys.stdout.write(text)
                continue
            lines = text.split("\n")
            if lines[0] == "GS PROJECT":
                print_document(lines, print)
            elif lines[0].split("\t")[0] == "SIZE":
                rows = [l.split("\t") for l in lines[1:] if l]
                print("  sloper list, %d sloper(s)" % len(rows))
                for r in rows:
                    print_sloper(r)
            else:
                print("  decodes, but is neither a sloper list nor a document")
        except (ValueError, IndexError) as e:
            print("  error: %s" % e)


if __name__ == "__main__":
    main(sys.argv[1:])
