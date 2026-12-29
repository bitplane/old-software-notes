#!/usr/bin/env python3
"""cpcbas.py FILE.BAS - list a tokenised Amstrad CPC (Locomotive BASIC) program, with or without its AMSDOS header."""
import sys, struct
T = dict(enumerate("AFTER AUTO BORDER CALL CAT CHAIN CLEAR CLG CLOSEIN CLOSEOUT CLS CONT DATA DEF DEFINT DEFREAL DEFSTR DEG DELETE DIM DRAW DRAWR EDIT ELSE END ENT ENV ERASE ERROR EVERY FOR GOSUB GOTO IF INK INPUT KEY LET LINE LIST LOAD LOCATE MEMORY MERGE MID$ MODE MOVE MOVER NEXT NEW ON ON_BREAK ON_ERROR_GOTO_0 ON_SQ OPENIN OPENOUT ORIGIN OUT PAPER PEN PLOT PLOTR POKE PRINT ' RAD RANDOMIZE READ RELEASE REM RENUM RESTORE RESUME RETURN RUN SAVE SOUND SPEED STOP SYMBOL TAG TAGOFF TROFF TRON WAIT WEND WHILE WIDTH WINDOW WRITE ZONE DI EI FILL GRAPHICS MASK FRAME CURSOR _E2 ERL FN SPC STEP SWAP _E8 _E9 TAB THEN TO USING > = >= < <> <= + - * / ^ \\ AND MOD OR XOR NOT".split(), 0x80))
F = {}
for base, s in ((0, "ABS ASC ATN CHR$ CINT COS CREAL EXP FIX FRE INKEY INP INT JOY LEN LOG LOG10 LOWER$ PEEK REMAIN SGN SIN SPACE$ SQ SQR STR$ TAN UNT UPPER$ VAL"),
                (0x40, "EOF ERR HIMEM INKEY$ PI RND TIME XPOS YPOS DERR"),
                (0x71, "BIN$ DEC$ HEX$ INSTR LEFT$ MAX MIN POS RIGHT$ ROUND STRING$ TEST TESTR COPYCHR$ VPOS")):
    for i, w in enumerate(s.split()): F[base + i] = w
def fl(b):
    m = struct.unpack('<I', b[:4])[0]; e = b[4]
    if not e: return 0
    s = -1 if m & 0x80000000 else 1
    return s * ((m | 0x80000000) / 2**32) * 2**(e - 128)
def line(b):
    o = ''; i = 0
    def name():
        nonlocal i
        s = ''
        while True:
            c = b[i]; i += 1; s += chr(c & 127)
            if c & 128: return s
    while i < len(b):
        c = b[i]; i += 1
        if c == 0: break
        if c == 1:
            if i < len(b) and b[i] in (0x97, 0xc0): continue
            o += ':'
        elif c in (2, 3, 4, 0x0b, 0x0c, 0x0d): i += 2; o += name() + {2: '%', 3: '$', 4: '!'}.get(c, '')
        elif 0x0e <= c <= 0x18: o += str(c - 0x0e)
        elif c == 0x19: o += str(b[i]); i += 1
        elif c in (0x1a, 0x1b, 0x1c, 0x1d, 0x1e):
            v = b[i] | b[i+1] << 8; i += 2
            o += ('&%X' % v) if c == 0x1c else ('&X' + bin(v)[2:]) if c == 0x1b else str(v)
        elif c == 0x1f: o += '%.9g' % fl(b[i:i+5]); i += 5
        elif c == 0x22:
            j = b.find(b'"', i); j = len(b) - 1 if j < 0 else j
            o += '"' + b[i:j].decode('latin1') + '"'; i = j + 1
        elif c == 0x7c: i += 1; o += '|' + name()
        elif c == 0xff:
            d = b[i]; i += 1; o += F.get(d, '?%02X' % d)
        elif c in (0xc0, 0xc5): o += T[c] + b[i:].split(b'\0')[0].decode('latin1'); break
        elif c >= 0x80: o += T.get(c, '?%02X' % c).replace('_', ' ')
        else: o += chr(c)
    return o
def listing(d):
    if len(d) > 128 and sum(d[:67]) & 0xffff == struct.unpack('<H', d[67:69])[0] and sum(d[:67]):
        d = d[128:128 + struct.unpack('<H', d[24:26])[0]]
    i = 0
    while i + 4 <= len(d):
        n, no = struct.unpack('<HH', d[i:i+4])
        if not n: break
        yield '%d %s' % (no, line(d[i+4:i+n])); i += n
if __name__ == '__main__':
    print('\n'.join(listing(open(sys.argv[1], 'rb').read())))
