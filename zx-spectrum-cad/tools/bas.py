import sys
T="RND INKEY$ PI FN POINT SCREEN$ ATTR AT TAB VAL$ CODE VAL LEN SIN COS TAN ASN ACS ATN LN EXP INT SQR SGN ABS PEEK IN USR STR$ CHR$ NOT BIN OR AND <= >= <> LINE THEN TO STEP DEF_FN CAT FORMAT MOVE ERASE OPEN# CLOSE# MERGE VERIFY BEEP CIRCLE INK PAPER FLASH BRIGHT INVERSE OVER OUT LPRINT LLIST STOP READ DATA RESTORE NEW BORDER CONTINUE DIM REM FOR GO_TO GO_SUB INPUT LOAD LIST LET PAUSE NEXT POKE PRINT PLOT RUN SAVE RANDOMIZE IF CLS DRAW CLEAR RETURN COPY".split()
d=open(sys.argv[1],'rb').read(); n=int(sys.argv[2]) if len(sys.argv)>2 else len(d); p=0
while p+4<=n:
    num=d[p]*256+d[p+1]; l=d[p+2]+256*d[p+3]; s=d[p+4:p+4+l]; p+=4+l
    if num>16383: break
    r='';i=0
    while i<len(s):
        c=s[i]
        if c==14: i+=6; continue
        if c==13: break
        if c>=165: k=T[c-165].replace('_',' '); r+=(k if r.endswith(' ') else ' '+k)+' '
        elif 16<=c<=21: i+=2; continue
        elif c in(22,23): r+='{%d,%d,%d}'%(c,s[i+1],s[i+2]); i+=3; continue
        elif 32<=c<127: r+=chr(c)
        else: r+='{%d}'%c
        i+=1
    print(num,r.replace('  ',' '))
