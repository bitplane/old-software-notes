| medfix.s - a small resident program of our own for EmuTOS, started from the AUTO folder.
| CAD-3D goes to low resolution through the system (Setscreen) for its full-screen colour picture, and comes back by setting the video chip itself.
| EmuTOS then goes on drawing as if there were 16 colours, and windows and menus come out in the wrong places.
| This looks at every XBIOS call whether the chip is back in medium while the system still counts four planes, and if so tells the system with Setscreen.
| It changes nothing in CAD-3D. Setscreen wipes the screen it is told about, so it gets a spare piece of memory for that moment.
start:  .short 0xA000
        lea base(%pc),%a1
        move.l %a0,(%a1)
        pea inst(%pc)
        move.w #38,-(%sp)
        trap #14
        addq.l #6,%sp
        clr.w -(%sp)
        move.l #34048,-(%sp)
        move.w #49,-(%sp)
        trap #1
inst:   lea old(%pc),%a1
        move.l 0xb8.w,(%a1)
        lea hook(%pc),%a1
        move.l %a1,0xb8.w
        rts
hook:   movem.l %d0/%a0,-(%sp)
        move.b 0xffff8260.w,%d0
        and.b #3,%d0
        cmp.b #1,%d0
        bne.s go
        move.l base(%pc),%a0
        cmp.w #4,(%a0)
        bne.s go
        lea busy(%pc),%a0
        tst.b (%a0)
        bne.s go
        st (%a0)
        movem.l %d1-%d7/%a1-%a6,-(%sp)
        move.l 0x44e.w,-(%sp)
        lea buf(%pc),%a1
        move.l %a1,0x44e.w
        move.w #1,-(%sp)
        moveq #-1,%d0
        move.l %d0,-(%sp)
        move.l %d0,-(%sp)
        move.w #5,-(%sp)
        trap #14
        lea 12(%sp),%sp
        move.l (%sp)+,0x44e.w
        movem.l (%sp)+,%d1-%d7/%a1-%a6
        lea busy(%pc),%a0
        sf (%a0)
go:     movem.l (%sp)+,%d0/%a0
        move.l old(%pc),-(%sp)
        rts
base:   .long 0
old:    .long 0
busy:   .short 0
buf:
