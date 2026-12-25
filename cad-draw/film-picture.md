# The picture

A faucet cut open down the middle, twice its real size, on a wide A3 sheet. Our own design with plain round sizes, not taken from a photo, a product or a standard. Beside it are its cup, its washer and a piece of its seat, pulled apart one above the other, with sizes.

All positions are the faucet's own millimetres. Zero is in the middle of the seat, where the washer comes down. y goes up.

| Part | Colour | Hatching | What it is |
|---|---|---|---|
| Body | brass | 45 degrees | one outline with curves, and one hole in it for the whole inside: pipe, seat, chamber and spout. The pipe is 10 wide inside, the spout 10 to 12, with walls of 3 to 4 |
| Bonnet | brass | 135 degrees | screws into the top of the body and holds the spindle. Drawn as a half and mirrored |
| Packing nut | brass | 45 degrees | goes over the bonnet and presses on the packing. Half and mirror |
| Packing | red | none | two rectangles beside the spindle |
| Spindle | brass | none, it isn't cut | 12 thick at the thread, 8 above it. The thread is 8 slanted lines, 2 apart |
| Cup | brass | 45 degrees | 20 outside, 16 inside, 3 deep |
| Washer | near black | none | 15 across, 4 thick, hole of 4 |
| Screw | brass | none | holds the washer and the cup on the spindle. Its head is 7 wide and hangs in the 10 mm hole |
| Handle | brass | none | seen from outside, one chain of curves |
| Water | blue, no edge | none | behind everything. Shut: in the pipe up to the rim, ending where the pipe ends. Open: also in the chamber and the spout, and a stream 8 wide below its mouth of 10 |
| Piece of the seat, at the side | brass | 45 degrees, like the body | half and mirror |

Handle, spindle, thread, screw, cup and washer are one group. Shut, the washer sits on the rim. Open, the group is 6 higher.

# The sizes

They're this faucet's sizes, made up for it. No standard is named.

| Question | Sum |
|---|---|
| The hole in the seat | 10 |
| The rim around it, 1.5 thick | 10 + 2 x 1.5 = 13 |
| The cup, inside | 16 |
| The washer has to be | over 13 and under 16 |
| 15: how far past the rim? | (15 - 13) / 2 = 1 all the way around |
| 15: how much room in the cup? | (16 - 15) / 2 = 0.5 all the way around |
| Does the rubber touch first? | the washer is 4 thick and the cup 3 deep, so it stands out by 1 |
| How many turns to open? | 6 / 2 = 3, with 2 mm to a turn |

14 would also go in, with 0.5 past the rim and 1 of room. 15 has more on the rim, and it's what we chose.

# Does it work?

Checked with `geo.py` and `check.py` before drawing, and again on the finished drawing.

- **Shut:** the washer covers the hole and the rim, so nothing gets past. The screw head has 1.5 of room in the hole.
- **Open:** the gap under the washer is 6. Around the edge of the hole that's 3.14 x 10 x 6 = 188 square mm. The hole itself is 79, so the water isn't held back. Around the cup there are 2 on each side, 138 square mm.
- **Room to move:** the top of the thread is at 24 shut and 30 open. The bonnet's ledge is at 32. The cup's top is at 13 open, and the bonnet starts at 16.
- **Thread in the bonnet:** 8 long shut, 14 open.
- **Putting it together:** the spindle goes up into the bonnet from below. Cup, washer and screw go on its end. The cup is 20 wide and the body's opening 24, so all of it goes in from the top, and the bonnet is screwed down. Then come packing, packing nut and handle.
- **Turning:** the thread lines rise to the right, as on an ordinary right-hand thread, so it shuts clockwise.
- **Packing:** the nut can still go down 3 before its inside meets the top of the bonnet, for when the packing wears.

Left out: the thread between bonnet and body and in the packing nut, the screw or pin that holds the handle, and the nut under the sink.

The picture is `film-picture.png`, with the water running. Both states, shut and open, are in the test data of `oldcad` as `faucet` and `faucet-open` in `tests/data/cad-draw`, without the lettering. The README there has every corner.
