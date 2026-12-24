# Imagemaster R/t 1.60: what's worth showing

- **Time** is what the program needs once it has been told what to do. For effects that's on the whole 640x400 test picture; in a smaller area it's under a second.
- **Looks** is 1 to 5, judged by eye on one test picture (`SYS:sunset.pmbc`) and the practice drawing.
- **Works** is how it went by mouse: *sure* (every time), *fussy* (needs the care described in `notes.md`), *script* (only tried by script command, on the whole picture).
- P > means the Process panel, C > the Compose panel.

## Painting

| Feature | How to get there | Time | Looks | Works |
|---|---|---|---|---|
| Smooth gradient fill | Paint > Palette for the colours, Fill Mode > horizontal, vertical or angled + Smooth, Area Fill | 0.4 s | 5 | sure |
| Radial fill with a moved bright spot, makes things look round | Fill Mode > radial + Smooth, X Hot and Y Hot | 0.5 s | 5 | sure |
| Airbrush | Set Brush, Set Blend > Peak, Draw Mode > Absolute Transparency | 0.6 s a stroke | 5 | sure |
| Smooth curves and closed curved shapes | spline icon | 0.3 s | 5 | sure |
| Lines that thin away | Draw Mode > Fade out | 0.4 s | 4 | sure |
| Line that runs through the colours | Draw Mode > Range + Autosize + Smooth | 0.4 s | 4 | sure |
| Smearing paint | Draw Mode > Absorbing | 0.5 s | 4 | fussy: it changes the brush |
| Tint, brightness and saturation brushes | Draw Mode | 0.7 s | 4 | sure |
| Text in outline fonts | Fonts | 1 s | 4 | sure |
| Cut a brush out of the picture and stamp it | Cut out Brush, Line Draw | 0.3 s | 4 | sure |
| Ready-made shapes | load shape icon, `SYS:IM/ishapes` | 0.2 s | 3 | sure |
| Flood fill | flood icon, Area Fill | 0.3 s | 3 | sure |
| Outline fill | Fill Mode > outline or inner outline, asks for a width | 0.4 s | 3 | sure |
| Brush tiles and bricks | Fill Mode | 0.4 s | 3 | sure |
| Undo | undo icon, `u` | instant | - | sure |

## Effects

| Feature | How to get there | Time | Looks | Works |
|---|---|---|---|---|
| Lightning | P > Special F/x > Lightning, draw a line, Summer Storm | 0.5 s | 5 | sure |
| Fire | P > Special F/x > Fire, draw a line, Torch or Candle | 0.7 s | 4 | sure |
| Star, flare and glow | P > Special F/x page 2 > Asterize, Four Star or Solar Flare | 1.7 s | 5 | sure |
| Swirl | P > Geometric > Swirl | 2.5 s | 5 | sure |
| Ripples on a pond | P > Geometric > Radial Wave | 1.7 s | 4 | sure |
| Dome (magnifier) | P > Geometric > Dome | 2.6 s | 4 | sure |
| Sparkles on bright spots | P > Special F/x page 2 > Make Shine | 0.8 s | 4 | sure; smudges large bright areas |
| Oil paint | P > Special F/x > Oil Brushed | 1.4 s | 4 | sure |
| Mirror | P > Geometric > Mirror | 0.6 s | 4 | sure |
| Motion, exploding and spiral blur | P > Geometric | 1 to 1.6 s | 4 | sure |
| Blur | P > Filters > Blur | 1.1 s | 4 | sure |
| Line drawing from a picture | P > Special F/x page 2 > Line Art, B & W + Black Line | 0.6 s | 4 | sure |
| Mosaic of round dots | P > Special F/x page 2 > Point Cellular | 0.5 s | 4 | sure |
| Colour shift, more colour, contrast | P > Standard Adj | 0.6 to 1.2 s | 4 | sure |
| Old photograph | P > Standard Adj > Antique | 0.6 s | 3 | sure |
| Any effect with a soft edge | P > Set Blend > Peak, then Unsharp Mask on | 0.7 s | 5 | sure |
| Random tiles | P > Special F/x > Random Tile, width 8 | 0.8 s | 3 | sure |
| Posterize, negative, false colours | P > Special F/x | 0.6 to 0.8 s | 3 | sure |
| Zig zag, shear | P > Geometric, P > Special F/x page 2 | 0.6 s | 3 | sure |
| Relief | P > Special F/x > Relief | 0.6 s | 3 | sure; the picture turns grey |
| Morph between two pictures | C > Morph | 1.2 s a frame | 4 | fussy: needs many points, or it's only a cross-fade |
| Warp with points | P > Special F/x > Warp Morph | 0.9 s | 4 | fussy: about 12 clicks, set the size first |
| Water colour | P > Special F/x > Water-Color | 0.9 s | 2 | sure; hard to see on a picture this size |
| Melt | P > Special F/x page 2 > Melt | 0.6 s | 2 | sure; only a few drips |
| Droop, 3-D Net, Lined, Blue-Print, Shadowed Elev | P > Special F/x or Geometric | under 1 s | 1 | sure; they spoil the picture |

## Areas, pictures and saving

| Feature | How to get there | Time | Looks | Works |
|---|---|---|---|---|
| Joining two areas | union, exclude, intersection, complement icons | instant | 4 | fussy: they stay on |
| Choosing an area by colour | colour icon, after P > Define Color | 0.5 s | 4 | fussy: several steps |
| Moving or sizing the last area | adjust icon | instant | 3 | sure; its outline is hard to see in HAM |
| Cutting something out with its own shape | P > Clipping > Clip Region | 0.3 s | 4 | sure |
| Putting it into the picture | C > Linear > Combine or Place with Anti-alias | 0.4 s | 4 | sure |
| Drop shadow | C > Controls > Shadow Enable, then Combine | 1 s | 4 | sure |
| Turning it in perspective | C > Perspective | about 1 s | 4 | fussy: many number boxes |
| Emboss and punch | C > Special | 1.8 s | 3 | sure |
| Negative see-through copy | C > Algebraic > Subtract | 0.5 s | 3 | sure |
| Zoomed-in painting | `z` or magnifier icon, click | instant | 3 | sure |
| Small pictures of everything loaded | Buffers > Select Primary | instant | 4 | sure |
| Save as PMBC | File I/O > Set Save Type, Save Image File | 3 s | - | sure, and exact; a cut-out with a mask can't be loaded back from the panel |
