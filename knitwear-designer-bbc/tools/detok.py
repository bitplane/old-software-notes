#!/usr/bin/env python3
"""detok.py FILE : list a tokenised BBC BASIC II program."""
import sys
K = """AND DIV EOR MOD OR ERROR LINE OFF STEP SPC TAB( ELSE THEN <line> OPENIN PTR PAGE TIME LOMEM HIMEM ABS ACS ADVAL ASC ASN ATN BGET COS COUNT DEG ERL ERR EVAL EXP EXT FALSE FN GET INKEY INSTR( INT LEN LN LOG NOT OPENUP OPENOUT PI POINT( POS RAD RND SGN SIN SQR TAN TO TRUE USR VAL VPOS CHR$ GET$ INKEY$ LEFT$( MID$( RIGHT$( STR$ STRING$( EOF AUTO DELETE LOAD LIST NEW OLD RENUMBER SAVE PUT PTR PAGE TIME LOMEM HIMEM SOUND BPUT CALL CHAIN CLEAR CLOSE CLG CLS DATA DEF DIM DRAW END ENDPROC ENVELOPE FOR GOSUB GOTO GCOL IF INPUT LET LOCAL MODE MOVE NEXT ON VDU PLOT PRINT PROC READ REM REPEAT REPORT RESTORE RETURN RUN STOP COLOUR TRACE UNTIL WIDTH OSCLI""".split()
def lines(d):
    i = 0
    while i + 3 < len(d) and d[i] == 13 and d[i+1] != 255:
        n, ln = d[i+1] << 8 | d[i+2], d[i+3]
        yield n, d[i+4:i+ln]; i += ln
def text(b):
    out, q, i = '', False, 0
    while i < len(b):
        c = b[i]
        if c == 34: q = not q
        if q or c < 128: out += chr(c) if 31 < c < 127 else '{%d}' % c
        elif c == 0x8D:
            x, y, z = b[i+1:i+4]; t = x * 4 & 255
            out += str(((t & 0xC0) ^ y) | (((t << 2 & 255) ^ z) << 8)); i += 3
        else:
            out += K[c-128] if c - 128 < len(K) else '{%d}' % c
            if c == 0xF4: out += ''.join(chr(x) if 31 < x < 127 else '{%d}' % x for x in b[i+1:]); break
        i += 1
    return out
for n, b in lines(open(sys.argv[1], 'rb').read()): print('%d %s' % (n, text(b)))
