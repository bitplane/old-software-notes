# Steps and times

All of it was played in CADRE 1.02 at hand speed by `play.py` and recorded in one session, after one start with a small saved model. `play.py` explains the words in the steps. Steps in brackets are cut out of the film.

- "Hand" is seconds at hand speed, without the cuts.
- "Film" is how long the line lasts in the film. Nothing is sped up more than 3 times.
- "Voice" is how long the line is spoken.

Line a1 stands on the swinging arm from g1, a2 on the turned frame from f1, and a3 on the empty form that b1 begins with.

The scene `arm` types the arm by itself. The other three start from the same arm with the ring and the blades already typed, which was done before (`FANRING`).

The program swings the frame faster than a film can show. Each swing has eight positions. `cut.py` takes them out of the recording, puts them back in order and shows 15 a second, which makes about one swing a second.

No start window, file window or folder is in the film.

| Chapter | Line | Hand | Film | Voice | Starts at |
|---|---|---|---|---|---|
| The job | a1 | 0.0 | 13.4 | 12.5 | 0:00.0 |
|  | a2 | 0.0 | 11.4 | 11.0 | 0:13.4 |
|  | a3 | 0.0 | 5.6 | 5.2 | 0:24.8 |
| The arm | b1 | 11.3 | 11.1 | 10.5 | 0:30.4 |
|  | b2 | 3.0 | 6.5 | 6.1 | 0:41.6 |
|  | c1 | 5.7 | 11.1 | 10.5 | 0:48.0 |
|  | c2 | 9.6 | 14.7 | 13.9 | 0:59.1 |
|  | c3 | 17.2 | 7.3 | 5.6 | 1:13.8 |
|  | d1 | 7.2 | 5.1 | 4.7 | 1:21.1 |
| The weight | e1 | 6.3 | 7.1 | 6.7 | 1:26.2 |
|  | e2 | 12.7 | 12.8 | 11.7 | 1:33.3 |
|  | e3 | 2.0 | 6.7 | 6.3 | 1:46.1 |
| The shaking | f1 | 16.2 | 10.1 | 9.6 | 1:52.8 |
|  | f2 | 11.8 | 12.2 | 11.6 | 2:02.9 |
|  | f2b | 8.4 | 7.6 | 7.1 | 2:15.2 |
|  | f3 | 8.6 | 8.0 | 7.5 | 2:22.7 |
|  | f4 | 4.1 | 10.9 | 10.5 | 2:30.7 |
|  | g1 | 18.5 | 13.7 | 10.8 | 2:41.6 |
| One brace | h1 | 6.1 | 7.3 | 6.8 | 2:55.3 |
|  | h2 | 12.7 | 10.5 | 9.8 | 3:02.6 |
|  | h3 | 9.5 | 8.1 | 7.7 | 3:13.1 |
|  | h3b | 8.1 | 4.1 | 3.7 | 3:21.2 |
|  | h4 | 29.8 | 15.9 | 11.4 | 3:25.3 |
| Two braces | i1 | 32.6 | 11.3 | 9.9 | 3:41.2 |
|  | i2 | 14.0 | 11.2 | 10.5 | 3:52.5 |
|  | i3 | 4.0 | 5.5 | 5.1 | 4:03.7 |
|  | j1 | 10.6 | 6.9 | 6.5 | 4:09.2 |
|  | j2 | 8.6 | 7.0 | 6.6 | 4:16.1 |
|  | j3 | 6.3 | 12.8 | 9.4 | 4:23.1 |

The film is 4:39.4 long with the card. Another 55 seconds of steps were cut out.

## The steps

    # Steps for play.py. Positions are screen positions on a display of 1450 x 1000.
    == new    # any model is open and there is nothing to save
    ( k:ctrl+n settle k:Return settle w:.5 )
    == arm    # goes on from new
    id=b1 w:.8 t:Arm_for_a_workshop_fan k:Tab k:Home k:shift+End t:FANARM ( 322,523 settle k:Return settle w:.5 )
    id=b1.1 t:1 k:Return t:0 k:Return t:0 k:Return t:0 k:Return w:.3 id=b1.2 t:4 k:Return t:500 k:Return t:0 k:Return t:0 k:Return w:.3
    id=b1.3 t:2 k:Return t:200 k:Return t:0 k:Return t:0 k:Return w:.3 t:3 k:Return t:350 k:Return t:0 k:Return t:0 k:Return w:.3
    id=b2 t:99 k:Return t:0 k:Return t:1000 k:Return t:0 w:1.2 shot:f-nodes ( 215,505 settle k:Return settle )
    id=c1 w:1 id=c1.1 t:1 k:Return w:.5 t:2 k:Return w:.6 t:99 k:Return w:1 shot:f-beam id=c1.2 w:1
    id=c2 m:240,425 w:1 id=c2.1 t:1.156E8 w:1.3 k:Return id=c2.2 t:2.934E10 w:1.3 k:Return id=c2.3 t:5.614E10 w:1.3 k:Return id=c2.4 t:2.243E10 w:1.3 shot:f-numbers
    id=c3 637,386 settle t:Arm_40x60x3 w:.4 k:Return settle w:.5 shot:f-named
    id=c3.1 640,644 w:.5 t:2 k:Return t:3 k:Return t:99 k:Return w:.3 783,386 w:.9 shot:f-list 300,451 w:.7 640,644 w:.5 t:3 k:Return t:4 k:Return t:99 k:Return w:.3 783,386 w:.7 300,451 w:.8 shot:f-beams ( 93,644 settle k:Return settle )
    id=d1 145,222 wipe t:1 w:.4 698,233 698,285 698,335 698,387 698,438 698,488 w:.8 shot:f-wall ( 176,614 settle k:Return settle )
    id=e1 w:.6 520,476 settle t:4 k:Return t:0 k:Return t:-294 k:Return t:0 w:1 shot:f-load ( 221,595 settle k:Return settle ) w:1.2 shot:f-arm
    id=e2 w:.3 k:alt+s w:.8 k:d settle w:.5 k:Return settle w:1.5 shot:f-bent id=e2.1 w:3 id=e2.2 k:alt+v w:.8 k:d settle w:2.5 shot:f-table
    id=e3 w:2
    == shake    # starts with FANRING open
    ( 574,160 settle ) shot:f-ring
    id=f1 w:2 1001,92 w:.2 985,129 985,129 985,129 985,129 985,129 985,129 985,129 985,129 w:.4 985,94 985,94 985,94 985,94 w:1.5 shot:f-turned id=f1.1 w:2
    id=f2 k:alt+e w:.7 k:o w:.7 166,96 settle w:.7 k:Return settle id=f2.1 k:alt+e w:.7 k:m settle w:.6 id=f2.2 400,340 wipe t:.03 w:.8 618,499 w:.6
    id=f2b m:317,280 w:3 shot:f-tick id=f2b.1 256,246 w:.5 378,246 w:.4 m:317,290 w:1.5 shot:f-mass ( 153,619 settle k:Return settle )
    id=f3 k:alt+s w:.8 k:v settle w:1 shot:f-modes k:Return settle shot:f-first id=f3.1 m:240,130 w:3
    id=f4 w:4
    id=g1 340,100 w:.3 340,100 w:.4 k:ctrl+a id=g1.1 m:240,130 w:6 id=z1 w:16 id=z2 k:ctrl+a w:.4 id=g1.2 209,97 w:.8 shot:f-second m:240,130 w:2 k:ctrl+a w:.5 id=g1.3 w:5 id=z3 k:ctrl+a w:.6
    == brace1    # goes on from shake
    id=h1 k:alt+e w:.7 k:n settle 367,565 settle t:5 k:Return t:0 k:Return t:-400 k:Return t:0 w:.8 shot:f-node5 ( 215,505 settle k:Return settle )
    id=h2 k:alt+e w:.7 k:s settle ( 695,130 w:.4 695,130 settle ) shot:f-editor id=h2.1 drag:230,235:890,732 settle w:.4 shot:f-boxed id=h2.2 307,698 w:.6 r:671,404 w:1 shot:f-green id=h2.3 70,589 settle w:.8 shot:f-added ( 70,631 settle )
    id=h3 k:alt+e w:.7 k:e settle 160,480 wipe t:5.412E7 k:Return t:4.447E9 k:Return t:4.447E9 k:Return t:2.524E9 w:.3 637,386 settle t:Brace_25x25x3 w:.3 k:Return settle ( 93,644 settle k:Return settle )
    id=h3b k:alt+e w:.7 k:b settle 463,660 settle t:5 698,233 698,285 698,335 698,387 698,438 698,488 w:.5 ( 176,614 settle k:Return settle )
    id=h4 ( 574,160 settle ) k:alt+s w:.7 k:v settle k:Return settle w:.4 985,129 985,129 985,129 985,129 985,129 985,129 985,129 985,129 985,94 985,94 985,94 985,94 w:.6 id=h4.1 209,97 m:240,130 w:3 shot:f-b1second id=h4.2 24,97 m:240,130 w:3 shot:f-b1first id=h4.3 340,100 w:.3 340,100 w:.4 k:ctrl+a m:240,130 id=h4.4 w:7 id=z4 k:ctrl+a w:.4
    == brace2    # goes on from brace1
    id=i1 k:alt+e w:.7 k:n settle k:Home settle 514,514 w:.3 514,514 w:.3 514,514 w:.3 514,514 settle id=i1.1 670,315 wipe t:300 w:.7 shot:f-moved 367,565 settle t:6 k:Return t:0 k:Return t:-400 k:Return t:-300 w:.7 ( 215,505 settle k:Return settle )
    k:alt+e w:.7 k:e settle 496,691 settle t:6 k:Return t:4 k:Return t:99 k:Return w:.4 783,386 w:.9 300,476 settle w:.5 shot:f-assigned ( 93,644 settle k:Return settle )
    id=i1.2 k:alt+e w:.7 k:b settle 463,660 settle t:6 698,233 698,285 698,335 698,387 698,438 698,488 w:.5 ( 176,614 settle k:Return settle )
    id=i2 ( 574,160 settle ) k:alt+s w:.7 k:v settle k:Return settle w:.4 985,129 985,129 985,129 985,129 985,129 985,129 985,129 985,129 985,94 985,94 985,94 985,94 ( 793,165 793,165 793,165 793,165 793,165 793,165 793,165 793,165 793,165 793,165 676,130 676,130 676,130 676,130 676,130 676,130 676,130 676,130 settle ) id=i2.1 m:240,130 w:3 shot:f-b2first id=i2.2 209,97 m:240,130 w:3 shot:f-b2second id=i2.3 24,97 m:240,130 w:1.5
    id=i3 w:4
    id=j1 340,100 w:.3 340,100 w:.4 k:ctrl+a m:240,130 id=j1.1 w:8 id=z5 k:ctrl+a w:.5
    id=j2 985,129 985,129 985,129 985,129 w:1.5 872,129 872,129 872,129 872,129 w:1.5
    id=j3 w:1 k:ctrl+t settle w:4 shot:f-full    # not back again: that squashes the picture
