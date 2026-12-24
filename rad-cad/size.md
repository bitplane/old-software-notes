# Rad CAD 1.01: how big it is, and how long the film should be

**One film of 3 to 3 and a half minutes, 4 at most.** It's one of the smallest programs we have. Going over 4 would mean waiting or repeating. The finished film, a hand pump, is 4:05 long with its end card. The script and steps are in `film-script.txt` and `film-steps.md`.

## Counts

27 commands in 6 menus, without Help and Done.

| Menu | Commands | Must show | Worth showing |
|---|---|---|---|
| Create | 7 | Polygon open and closed, Line | Circle or Rectangle |
| Erase | 3 | | |
| Objects | 10 | 3-D, Rotate, Cleanup, Move, Animate | Undo, Copy |
| File | 2 | Save | |
| Misc | 4 | Mouse Coords | |
| Exit | 1 | | |

Also 8 steps for spinning, 7 for circles, 3 axes, 4 kinds of paint, 3 screens. One colour, one line, one file format.

## Times

The practice pump took 17 steps in 132 seconds with the hand at twice its slow speed. That is a whole drawing, from the empty screen to movement.

| Film | Steps | Working time | With talk |
|---|---|---|---|
| Only the spin and the movement | 10 | 1.5 min | about 2 min |
| **One film** | **17 to 20** | **2.5 min** | **3 to 3.5 min** |
| Every command once | 30 | 4 min | about 5.5 min, and dull |

The first column of times is measured for the pump. The rest is my judgement.

## What looks good

- An outline that becomes a 3D net in under a second.
- Tipping the net by 15 degrees, so that a bucket gets an inside.
- The end: a finished drawing starts to work. Leave it running for ten seconds.

## What looks poor

- Thin white lines on black, and nothing else. Double the picture.
- Movement at normal emulator speed is a flicker, 4 to 8 times a second. Slow DOSBox-X down before Animate, to about 1 turn a second. That also keeps it under 3 flashes a second.
- Big moving shapes. They're seen half drawn. Keep moving parts under about ten lines.
- Nothing is hidden, so lines cross where parts overlap. Leave gaps.
- The start button says "Go For It Dude", and the start box and Information name the author.
- The menus are small. Zoom in on them in the cut.

## Traps while filming

1. Turn on Mouse Coords and set DOSBox-X's speed before the take.
2. Set circles with the pointer a bit below the centre's height.
3. Cleanup > UNDO before the moving step. Without it the 3D parts flip to their outline. It could be shown on purpose, as the one mistake in the film.
4. One click stops Animate, then wait up to 3 seconds. Or cut while it runs.
5. Save before Load. Overwrite clears the screen at once.
6. Keep spun shapes above y 454, or marks stay below the frame until the program is left.

## Ideas for subjects

In each, someone needs the drawing to make, repair or explain something. The moving parts are simple.

1. **A hand pump whose handle broke.** A blacksmith is to forge a new one and has to see how far it swings and how far it lifts the rod. Spun body and bucket, handle and rod move. The practice drawing shows that this works.
2. **A gate latch.** The bar has to clear its catch when the thumb piece is pressed, and the drawing goes to whoever makes it. Bar and thumb piece move, the posts have spun knobs.
3. **A turned table leg.** One of four is missing, and the turner needs its outline. The leg stays still, and the gouge moves along it. Close to the chess piece of ProtoCAD 3D, so less fresh.
4. **A pedal for a grindstone.** Someone is to build the frame, and wants to know where the rod goes when the foot goes down. Pedal, rod and crank move, the stone is a spun shape that stays still.
5. **A float valve for a water trough.** It lets water in too late, and the arm has to be bent. The float goes up, the arm turns, the plug closes. The float is a spun ball, so give it 8 sides or fewer, or draw it flat.

I'd take the pump. It uses 3-D, all three ways of changing and Animate, and is clear at a glance. X-CAD's film has a wind pump, but that is another machine.
