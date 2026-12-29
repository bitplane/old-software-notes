#!/usr/bin/env python3
"""detok.py FILE - list a tokenised BBC BASIC V program."""
import sys
T=('OTHERWISE AND DIV EOR MOD OR ERROR LINE OFF STEP SPC TAB( ELSE THEN <ln> OPENIN PTR PAGE TIME LOMEM HIMEM ABS ACS ADVAL ASC ASN ATN BGET COS COUNT DEG ERL ERR EVAL EXP EXT FALSE FN GET INKEY INSTR( INT LEN LN LOG NOT OPENUP OPENOUT PI POINT( POS RAD RND SGN SIN SQR TAN TO TRUE USR VAL VPOS CHR$ GET$ INKEY$ LEFT$( MID$( RIGHT$( STR$ STRING$( EOF <c6> <c7> <c8> WHEN OF ENDCASE ELSE ENDIF ENDWHILE PTR PAGE TIME LOMEM HIMEM SOUND BPUT CALL CHAIN CLEAR CLOSE CLG CLS DATA DEF DIM DRAW END ENDPROC ENVELOPE FOR GOSUB GOTO GCOL IF INPUT LET LOCAL MODE MOVE NEXT ON VDU PLOT PRINT PROC READ REM REPEAT REPORT RESTORE RETURN RUN STOP COLOUR TRACE UNTIL WIDTH OSCLI').split()
X6={0x8e:'SUM',0x8f:'BEAT'}
X8=dict(enumerate('CASE CIRCLE FILL ORIGIN POINT RECTANGLE SWAP WHILE WAIT MOUSE QUIT SYS INSTALL LIBRARY TINT ELLIPSE BEATS TEMPO VOICES VOICE STEREO OVERLAY'.split(),0x8e))
d=open(sys.argv[1],'rb').read(); i=0
while i<len(d)-1 and d[i]==13 and d[i+1]!=255:
    n=d[i+1]*256+d[i+2]; L=d[i+3]; b=d[i+4:i+L]; i+=L
    s=''; j=0; q=False
    while j<len(b):
        c=b[j]; j+=1
        if c==34: q=not q; s+='"'; continue
        if q or c<0x7f: s+=chr(c)
        elif c==0x8d:
            a,x,y=b[j:j+3]; j+=3; a^=0x54
            s+=str(((x^((a<<2)&0xc0))&255)|(((y^((a<<4)&0xc0))&255)<<8))
        elif c in (0xc6,0xc8): s+=(X6 if c==0xc6 else X8).get(b[j],'?'); j+=1
        elif c==0xc7: s+='<cmd>'; j+=1
        else: s+=T[c-0x7f]
    print(n,s)
