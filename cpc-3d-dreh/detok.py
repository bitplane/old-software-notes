import sys,struct
S="END FOR NEXT DATA INPUT DIM READ LET GOTO RUN IF RESTORE GOSUB RETURN REM STOP".split()
T={}
def add(start,words):
    for i,w in enumerate(words.split()):
        if w!='_': T[start+i]=w
add(0x80,"AFTER AUTO BORDER CALL CAT CHAIN CLEAR CLG CLOSEIN CLOSEOUT CLS CONT DATA DEF DEFINT DEFREAL DEFSTR DEG DELETE DIM DRAW DRAWR EDIT ELSE END ENT ENV ERASE ERROR EVERY FOR GOSUB GOTO IF INK INPUT KEY LET LINE LIST LOAD LOCATE MEMORY MERGE MID$ MODE MOVE MOVER NEXT NEW ON ON_BREAK ON_ERROR_GOTO ON_SQ OPENIN OPENOUT ORIGIN OUT PAPER PEN PLOT PLOTR POKE PRINT ' RAD RANDOMIZE READ RELEASE REM RENUM RESTORE RESUME RETURN RUN SAVE SOUND SPEED STOP SYMBOL TAG TAGOFF TROFF TRON WAIT WEND WHILE WIDTH WINDOW WRITE ZONE DI EI FILL GRAPHICS MASK FRAME CURSOR _ ERL FN SPC STEP SWAP _ _ TAB THEN TO USING > = >= < <> <= + - * / ^ \\ AND MOD OR XOR NOT")
F={}
def addf(start,words):
    for i,w in enumerate(words.split()): F[start+i]=w
addf(0,"ABS ASC ATN CHR$ CINT COS CREAL EXP FIX FRE INKEY INP INT JOY LEN LOG LOG10 LOWER$ PEEK REMAIN SGN SIN SPACE$ SQ SQR STR$ TAN UNT UPPER$ VAL")
addf(0x40,"EOF ERR HIMEM INKEY$ PI RND TIME XPOS YPOS DERR")
addf(0x71,"BIN$ DEC$ HEX$ INSTR LEFT$ MAX MIN POS RIGHT$ ROUND STRING$ TEST TESTR COPYCHR$ VPOS")
def name(b,i):
    s=''
    while True:
        c=b[i]; i+=1; s+=chr(c&127)
        if c&128: return s,i
def real(x):
    e=x[4]
    if e==0: return '0'
    m=struct.unpack('<I',x[:4])[0]; sign=-1 if m&0x80000000 else 1; m|=0x80000000
    return '%.9g'%(sign*m*2.0**(e-128-32))
def detok(b):
    if len(b)>128 and sum(b[:67])==b[67]+256*b[68]:
        n=b[24]+256*b[25]; typ=b[18]; b=b[128:128+n]
        if typ&1: sys.exit('protected')
    i=0; out=[]
    while i+4<=len(b):
        L=b[i]+256*b[i+1]
        if L==0: break
        no=b[i+2]+256*b[i+3]; j=i+4; s=''
        while j<i+L-1:
            t=b[j]; j+=1
            if t==0: break
            if t==1:
                if j<len(b) and b[j] in (0x97,0xc0): continue
                s+=':'
            elif t in (2,3,4,0x0d):
                j+=2; n,j=name(b,j); s+=n+{2:'%',3:'$',4:'!',0x0d:''}[t]
            elif t in (0x0b,0x0c): j+=2; n,j=name(b,j); s+=n
            elif t in (7,8,9,10): j+=0; 
            elif 0x0e<=t<=0x18: s+=str(t-0x0e)
            elif t==0x19: s+=str(b[j]); j+=1
            elif t in (0x1a,0x1e): s+=str(b[j]+256*b[j+1]); j+=2
            elif t==0x1b: s+='&X'+bin(b[j]+256*b[j+1])[2:]; j+=2
            elif t==0x1c: s+='&%X'%(b[j]+256*b[j+1]); j+=2
            elif t==0x1d:
                a=b[j]+256*b[j+1]; j+=2; off=a-0x170
                s+=str(b[off+2]+256*b[off+3]) if 0<=off<len(b)-3 else '@%X'%a
            elif t==0x1f: s+=real(b[j:j+5]); j+=5
            elif t==0x22:
                e=b.find(b'"',j,i+L-1); e2=e if e>=0 else i+L-1
                s+='"'+b[j:e2].decode('latin1')+('"' if e>=0 else ''); j=e2+(1 if e>=0 else 0)
            elif t==0x7c:
                j+=1; n,j=name(b,j); s+='|'+n
            elif t==0xff:
                s+=F.get(b[j],'?F%02X'%b[j]); j+=1
            elif t in (0xc0,0xc5):
                e=i+L-1; s+=("'" if t==0xc0 else 'REM')+b[j:e].decode('latin1'); j=e
            elif t<0x80: s+=chr(t)
            else: s+=T.get(t,'?%02X'%t)
        out.append('%d %s'%(no,s.rstrip('\0'))); i+=L
    return out
for l in detok(open(sys.argv[1],'rb').read()): print(l)
