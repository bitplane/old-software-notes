; PRNHOOK.COM - stands in for the PC-98 printer BIOS (INT 1Ah), which DOSBox-X lacks:
; says "ready" and keeps every printed byte in memory. PRNDUMP.COM writes them to PRN.OUT.
        org 100h
        jmp install
old:    dd 0
len:    dw 0
isr:    cmp ah,10h
        je ready
        cmp ah,11h
        je put
        cmp ah,12h
        je ready
        cmp ah,0F0h
        je query
        jmp far [cs:old]
put:    push bx
        mov bx,[cs:len]
        cmp bx,16384
        jae full
        mov [cs:bx+buf],al
        inc word [cs:len]
full:   pop bx
ready:  mov ah,1
        iret
query:  push cs
        pop es
        mov bx,buf
        mov cx,[cs:len]
        iret
buf:    times 16384 db 0
install: mov ax,351Ah
        int 21h
        mov [old],bx
        mov [old+2],es
        mov ax,251Ah
        mov dx,isr
        int 21h
        mov dx,install
        int 27h
