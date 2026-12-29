; SETKEYS.COM - set the PC-98 key strings that AI-CAD 1.13 reads, with INT DCh CL=0Dh:
;   f.1..f.10 (AX=1..10) and Shift+f.1..f.10 (AX=11..20) = 1Fh '1'..':'
;   ROLL UP, ROLL DOWN, INS, DEL, up, left, right, down, HOME CLR, HELP, Shift+HOME (AX=21..31) = 1Eh '1'..';'
; AI-CAD writes these itself into PC-98 MS-DOS's own key table, which DOSBox-X does not have.
bits 16
org 100h
        mov bl,1
n:      mov al,bl               ; f.n and shift f.n
        dec al
        xor ah,ah
        mov cl,10
        div cl                  ; ah = 0..9
        add ah,'1'
        mov byte [buf],1Fh
        cmp bl,20
        jbe s
        mov ah,bl
        sub ah,21
        add ah,'1'
        mov byte [buf],1Eh
s:      mov [buf+1],ah
        mov al,bl
        xor ah,ah
        mov cl,0Dh
        mov dx,buf
        push bx
        int 0DCh
        pop bx
        inc bl
        cmp bl,31
        jbe n
        int 20h
buf:    times 32 db 0
