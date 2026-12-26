# Isoptikon 2.0: raw notes

Isoptikon 2.0, University of Crete, August 1999, for Windows 95. It draws plane geometry. **Its `.iso` files aren't CD images.** Everything here was seen in the program unless it's marked *(read)* or *(not tried)*.

The guide, `docs/isoptikon.md` in oldcad, has the steps. Here is what it leaves out. The file is in `format.md`, the counts and the film are in `size.md`.

## Source and terms

`isoptik2.zip`, 866,412 bytes, sha256 `da0a93f5449b...`, from DiscMaster item 10270, `disc4/cad`. The readme says: freeware, may be passed on freely, no commercial use without the authors' permission. No key, no time limit, no reminder. Our copy was never changed.

## The main thing to know

**It isn't a program where a drawing moves when you drag a point.** It looks like one, but nothing is linked. We tried it: a segment drawn at right angles to another stayed where it was when the first was dragged, and so did the circle around a triangle. The help says so too *(read)*.

Two things do move:

- a curve from a formula, when one of its named values is changed in its data window
- the point of a locus script, which PLAY puts somewhere else each time

## Running it

It runs in 64-bit Wine on a hidden display, unchanged, without network, in a sandbox. `tools/start` starts it, `tools/fresh` starts it anew.

We saw it crash once. The script window had been opened, closed with Escape, and Start pressed where it had been. We didn't look for the exact cause.

- After File > New the sheet sits elsewhere in the window than after a start. 0, 0 is at 363, 412 on the screen instead of 383, 369.
- Colours, widths, text styles and alignment act at once on the object that's active, and stay for the next, also after File > New. The shape just drawn is active. Pick Select and click an empty place first. We recoloured the wrong shape many times.
- A click followed quickly by a drag from the same place counts as a double click and opens the data window.
- The old edit fields don't know Ctrl+A. End, then Shift+Home, selects the line.
- The save window shows only `.iso`, and warns before it overwrites.
- Undo goes back one step *(read)*.

## Tools and what they leave

| Tool | How | What you get |
|---|---|---|
| Segment, line, circle, arc | drag. The arc wants a second drag | |
| Triangle, angle, parallelogram | drag the first side, then drag to the third point | |
| Regular polygon | drag from the middle to a corner | 6 sides at first, set in Drawing Parameters |
| Circle through 3 points | drag from the first to the second, then a drag that ends at the third | the circle, without the points |
| Circle touching 3 shapes | click each | every solution, up to eight. We got 4 with two lines and a circle |
| Common tangents of two circles | click both | 4 segments |
| Tangent from a point | click the circle, drag | 2 segments. From inside the circle: nothing, and no message |
| Orthogonal, parallel | click the segment, drag | a segment |
| Crossings (Edit > Intersection) | select two shapes, the second with Shift | all crossings as points |
| Divide | click a segment or circle | points. On a circle they start where you clicked |
| Rotate, Homothety, Reflexion | select, then the command | a copy. The original stays |

With no crossing the message is "Pardon me, it seems that the objects you selected, have no intersection points".

**Which crossing?** The point tool with Ctrl takes the one nearest to the click. With Shift it takes the nearest place on a shape.

## The data window

Double click an object. It lists places, lengths, radius, area. A row with "=" can be changed with the two arrows. STEP is how much.

- **Holding an arrow hardly repeats: 7 steps in 4 seconds, and only 3 different pictures on the screen.** Clicking fast is much better: 36 clicks gave 36 pictures in 4 seconds. This was in Wine. Windows 95 may have been different.
- "Modify a Copy of this" leaves the first one where it is, so a family of curves builds up *(read)*.
- "Text-box" writes the list on the sheet as ordinary text. It doesn't follow later changes.

## Curves

Drawing > Graphs/Curves > Define Curve. The form is `Real a = 3, b = 1.5; Point Oval(Real t) = (a*cos(t), b*sin(t));`. The fields below are first value, last value, number of points, the distance at which a curve is cut, and which formula of the text.

- `pi` works, also in the fields.
- With 12 steps the oval stayed open. With 24, 48 and 60 the last point was there.
- "Its String" writes the formula, with the matrices, into a text box.

There are no ellipses or other conics from points or foci. An oval is a curve with a formula, or a circle on a sheet with different units for x and y.

## The locus script

Settings > Show Script. Start records what you draw as lines of text, Stop ends it. They can be typed too. The one we used:

    L10 Circle Center (-4,0) (-3,0) ;
    L20 Point Variable L10 ;
    L30 Line (0,-5) (4,-5) ;
    L40 Line Parallel L30 L20 ;
    L50 Point Endpoint L40 P0 ;
    L60 Circle Center L20 L50 ;
    L70 Circle Center (2,0) (2,3) ;
    L80 Point Intersection L60 L70 ;
    L90 Line L20 L80 ;
    L100 Point Center L90 ;

It's a crank of length 1 at -4, 0, a rod of 4, and a rocker of 3 that hangs at 2, 0. The last point is the middle of the rod. A rod of fixed length isn't in the language. The way round it: draw its length somewhere, take a parallel through the moving point, and a circle around that point through the end.

- Exactly one line must be `Point Variable`, a point that runs along a shape.
- The last line must be a point or a circle.
- **PLAY** draws everything once, with the running point at a random place. Each time it draws it anew, over the old one.
- **Set 20 locus-pts** draws only the places of the last point, for 20 places of the running one. The first and the last are the same, so 19 are different. The field Pts changes the number *(not tried)*.
- `Point Intersection` takes one of two crossings, the same one all the way round in our case. `the other` at the end takes the other one.
- If there's no crossing at the start, the message is "Last line must be point or circle", which doesn't help much. If it's missing only for part of the way, those points are left out: 10 of 20 came.
- `Point Ratio L30 r` is A - r · B, divided by 1 - r. So 1 divides by zero. It drew nothing, said nothing, and saved 20 points at infinity.
- `Line Endpoint L20 (4,2)` as the program records it can't be played back. It wants `P0` or `P1` at the end.
- PLAY is grey until something was recorded or set.
- "Get from doc" did nothing for us, neither with a text box that was selected nor with the maker's sample open.
- The script isn't saved. Put it in a text box if you need it again.

## Pictures

- Drawing > Restricted pict: drag a frame. It becomes a picture of that part, BMP or EMF, lying on top. Drag it away.
- Export Picture saves the selected one, only in its own kind. A BMP picture can't be saved as EMF: nothing happens, without a message.
- An exported EMF has the whole drawing in it, not only the part in the frame.
- Import picture takes BMP and EMF *(EMF not tried)*. It lands with its corner at 0, 0.

## Not tried

Printing, the print preview, adding pages to the sheet, most of the tools for the cubics (group operation, involutions, angle animation), radical axis, inversion circle, Apollonian circle, Undo beyond one step, From Text-box, copying to other programs.
