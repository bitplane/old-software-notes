| FONTFIX.PRG (AUTO folder). EmuTOS keeps the 8x8 system font header in ROM; CADproject writes its next_font
| field to hang its own fonts on the chain. This copies the header to resident RAM and points Line-A's table at it.
| Build: m68k-linux-gnu-as -m68000 fontfix.s -o f.o && m68k-linux-gnu-objcopy -O binary f.o f.bin && python3 -I mkprg.py f.bin FONTFIX.PRG
start:  .word 0xA000                 | Line-A init: a1 = table of three font headers
        movea.l 4(%a1),%a0           | the 8x8 header
        lea copy(%pc),%a2
        movea.l %a2,%a3
        moveq #21,%d0                | 22 longs = 88 bytes
1:      move.l (%a0)+,(%a3)+
        dbra %d0,1b
        move.l %a2,4(%a1)
        clr.w -(%sp)
        move.l #(256+end-start),-(%sp)
        move.w #0x31,-(%sp)          | Ptermres
        trap #1
        .even
copy:   .space 88
end:
