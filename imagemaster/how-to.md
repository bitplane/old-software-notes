# Imagemaster R/t 1.60: how to use it

Everything here was tried by mouse in the emulator unless it says **(manual)**, which means it was only read, or **(script)**, which means it was only tried with a script command.
Positions are pixels of the Amiga's own screen, 640 wide and 512 high (PAL), with 0,0 at the top left. `studio.py` uses the same ones.
Times are from the emulator set up as below, which is far quicker than a real Amiga. What is worth showing is in `features.md`.

## 1. Starting it

All of this runs from `~/tmp/imagemaster` here and works on the emulator machine over ssh. The emulator only ever runs on the emulator machine.

| Command | What it does |
|---|---|
| `./up 1` | starts the emulator from saved memory: 6 seconds later the program is on its main panel with no picture loaded |
| `./up` | starts it properly (about 23 seconds) |
| `T=14400 ./up 1` | the same, but it runs for 14400 seconds before stopping itself (7200 if not given) |
| `./p < file.py` | runs Python on the emulator machine with `s` = the mouse and `shot('name')` = take a picture, which ends up in `work/`. `T=300 ./p` gives it longer than 110 seconds. `./p sheet` also puts the pictures together in `work/o.png` |
| `./peek` | takes a picture now, in `work/peek.png`, without disturbing anything |
| `./x "entire;oil"` | sends script commands and shows the answers and times |
| `./r 'touch stop'` | stops the emulator and its display |

- `p` and `x` wake the emulator and pause it again afterwards. Only one program can use the mouse at a time; a second one refuses to start.
- **The emulator settings matter.** 68020 with JIT, `cpu_speed=max`, no warp. Then oil on a whole picture takes 1.4 seconds; as a plain 68020 it took over 80. JIT with warp garbles the picture, and a 68040 doesn't work with the scripts.
- For the first few seconds the emulator writes a line of its own ("OPENGL DRIVER...") across the bottom of the panel. Wait for it to go before recording. `studio.py` waits too.
- The window is exactly twice the Amiga's size, 1504x1144 at (208,28) on display :131. So the picture is sharp and each Amiga pixel is 2x2.
- The program's own defaults are saved: PAL, hi-res HAM with lace, dither 63, no image path. F11 replaces the saved memory (`states/Default/Saved State 1.uss`) with whatever is on the screen, so don't press it by accident.

## 2. Getting around

The panel takes up the bottom quarter, from y=386. The picture shows above it and carries on underneath.

- **Right mouse button or Return**: hides the panel and shows the whole picture, and brings it back.
- **Done** goes back a level. **Exit IM** (585,487) asks first: "Click Here To Quit" or "Click Here To Return".
- The bottom line explains whatever the pointer is over.
- `Studio(speed=1.0)` moves the mouse like a person. `./p` uses 2.5, which is fine for trying things; `SPEED=1 ./p` changes it.

**Main panel**: File I/O (255,455), Buffers (255,471), Display (255,487), Info (355,455), Macro (355,471), Setup (355,487), Compose (455,455), Process (455,471), Paint (455,487), Help (585,455). Paint and Process are grey until there's a picture. Compose is grey until there's a secondary picture as well.

**Icons**, the same on every panel that works on the picture:

| y=404 | x | y=429 | x |
|---|---|---|---|
| freehand | 250 | load a shape / save a shape | 192 / 220 |
| rectangle from a corner | 278 | dotted freehand | 250 |
| oval, dragged from the middle outwards | 306 | rectangle from the middle | 278 |
| arcs | 334 | polygon | 306 |
| shape from a corner | 362 | spline (smooth curve) | 334 |
| rectangle by numbers | 390 | shape from the middle | 362 |
| flood fill | 418 | by colour | 390 |
| adjust the last area | 446 | entire picture | 418 |
| complement / intersection / union | 482 / 510 / 538 | the same area again | 446 |
| undo | 578 | exclude | 482 |
| zoom in | 608 | film strip / zoom out | 578 / 608 |

**New picture**: Buffers > New Buffer (310,411) > Custom. X (65,415), Y (168,415), Initialize to Color (510,421), Done, three colour sliders, Done, then "New Buffer As Primary". 640x512 is one picture pixel for each screen pixel, so the whole picture is seen while drawing and a position on the screen is the same position in the picture. (A 640x400 picture is stretched to fill the 512 lines.) `s.new(640,512,(244,236,214))`, 26 seconds at normal mouse speed.

**Screen modes** (Display > Select Mode):
- **Hi-Res HAM, Lace, dither 63** is the best: smooth, and flat colours stay clean. While an outline is being dragged it leaves coloured streaks to the right of it, which go when the shape is done. A few faint streaks can stay after an undo; `r` redraws the picture.
- Hi-Res 256 colours has clean outlines, but photographs and gradients are visibly speckled.
- Super Hi-Res HAM shows a corrupted picture. Don't use it. Super72 wasn't tried.
- NTSC or PAL is in Setup and needs the program to be restarted. NTSC only shows 400 lines.

**Zoom**: press `z` or the magnifier icon, then click on the picture: it's shown twice as big around there. Painting works while zoomed. The icon at (608,429) goes back.

**Keys**: `u` undo, `r` redraw, `z` zoom, `a` starts the last effect again and waits for a new area, Return, Escape. From the manual only: `s` swap primary and secondary, `>` and `<` zoom out and in, `p` show the palette, `n` onion skin, `w` pick a colour.

## 3. Painting

Paint panel: Line Draw (64,455), Area Fill (64,471), Fonts (64,487), Choose Brush (175,455), Cut out Brush (175,471), Set Brush (175,487), Draw Mode (281,455), Fill Mode (281,471), Set Blend (281,487), Palette (380,455), Mapping (380,471), Set Color (380,487), Range (478,455), 2nd Range (478,471), Swap (478,487), Load and Save Settings (574,455 and 471), Done (574,487).

**The order is always**: pick the icon, click Line Draw or Area Fill, draw on the picture as many times as you like, right button to come back. The pointer turns into a cross when the program is ready for the next shape. On dark colours the cross can hardly be seen.

| Tool | How |
|---|---|
| freehand | hold the left button and draw |
| rectangle, oval, shape | drag. The oval starts from its middle |
| polygon, spline | left button for each point, **right button for the last one**. As a line it stays open, as a fill it closes itself. Two points make a straight line |
| arc | left button at the start, right button at the end, then left button where it should bulge to. It reaches about two thirds of the way |
| dotted | like freehand, but only leaves a dab every so often |
| flood fill | click inside. A right click on its icon sets how different the colours may be **(manual)** |
| shape | hexagon until another is loaded; there are 60 or so in `SYS:IM/ishapes` (stars, fish, egg, skylines, continents). Only rectangles, ovals and shapes are dragged |

Lines take 0.1 to 0.8 seconds to appear after the button is let go. While drawing, the line is a plain coloured trail and not the real brush.

**Brush**: Set Brush has size (80,450 and 190,450), colour and Ellipse (516,457). Round or square, any size. Every new brush is also a new small picture in the list of loaded pictures. Set Brush also sets the fill colour. **Opening the palette changes the fill colour to whatever cell is selected there, so set the brush again after making a gradient.**

**Draw modes** (`shots/draw-modes.png`, in this order from the top: brush, solid, absorbing, range, tint, saturation, brightness, anti-alias, low pass, sharpen, absolute, additive, fade out, fade in, fade through, range with absolute, wet absorbing, solid with absolute):
- *Range* changes along the line through the colour range. Switch on Autosize and Smooth.
- *Absorbing* smears the picture along with the brush. **It changes the brush for good**, so make a new one afterwards.
- *Tint* only changes the hue, *brightness* and *saturation* only that. Good for shading something already drawn.
- *Fade out* makes a line thin away, which is right for grass and hair.
- *Rip, rub through, chroma and luma rub* need a secondary picture and weren't tried.

**Airbrush**: a round brush of 20 to 50, Set Blend > Peak, Draw Mode > brush with Absolute Transparency and Auto Fade. Soft and convincing; the best way to shade. `s.airbrush(30,(120,104,128))`. It can't be kept inside a shape, so it goes over the edges: shade first and draw what's in front afterwards, or keep away from the edge.

**Fill modes** (`shots/fill-modes.png`): plain, horizontal, vertical, at an angle, radial, tiled with the brush, outlines and more. With *Smooth* on they are proper gradients. The first colour of the range is at the top, left or **outside**. X Hot and Y Hot (0 to 32, 16 is the middle) move the bright spot of a radial fill, which is what makes a ball or an apple look round.
- **To paint the whole picture use the "entire" icon and Area Fill** (`s.fillarea('entire')`, 0.9 seconds). It fills at once. A rectangle dragged to the right edge leaves the last column unpainted, and an effect used there later spreads that into a visible sliver. A polygon with points on the edge does reach it. A closed spline rounds its corners, so give a corner in the bottom of the picture as a polygon.
- *Cylinder* gave plain colour and *emboss* could hardly be seen. The two *dual* modes mix two ranges.

**Gradients**: Range, pick one of 10 slots. Palette, left click a cell and set its colour, right click another and set that, Sprd, click the long range bar (280,254), Done. `s.gradient([(100,(36,44,104)),(120,(236,166,120))])`, 25 seconds. The palette screen has no numbers to type; only sliders.

**Text**: Fonts, choose a font and size, OK, type the words, Return. The words are now the brush: click with Line Draw and freehand to stamp them. CGTimes, CGTriumvirate and LetterGothic are smooth at any size. It uses the brush colour. `s.write('Words',200,120,size=60)` puts the middle of the words there; 20 seconds at speed 2.5.

**Part of the picture as a brush**: pick an icon, Cut out Brush, "Cut out area without transparency", draw round it, Done for the name. An oval or polygon keeps its shape. Each click with Line Draw stamps it.

**Undo**: one step. A second press brings it back. It covers painting, effects and compositions, exactly.

## 4. Choosing an area

Every effect asks for an area with the same icons.
- After the area is drawn, the effect either happens at once or shows its settings first. Then it goes back to its panel.
- **Escape** gets out of drawing an area. The right button only does that in the Paint panel.
- **Joining areas**: union (both), intersection (only where they overlap), complement (one or the other), exclude (all but this one). They work on the area before, and **they stay on until clicked again**, all four at once if you let them. `s.combine('union')` sets them, `s.combine()` turns them all off.
- **Adjust**: shows the last area with handles. Drag the middle to move it or a handle to size it, then the right button does the effect (only once something has been dragged). This one stays on as well.
- **By colour**: asks for a colour. Clicking on the picture does nothing there. Get the colour first with Process > Define Color and a small area on the picture, then press Set to Foreground, choose Key on RGB, and set Var (60 took the whole sun in the test picture).
- **Soft edges**: Process > Set Blend > Peak, then Unsharp Mask in the Process panel turns green. Every effect now fades out towards the edge of its area. This is the difference between an effect that looks pasted on and one that looks right. The blend also softens Compose.

## 5. Effects

Process, then a group:
- **Special F/x**, page 1: Lightning, Fire, Oil Brushed, Water-Color, Relief, Random Tile, 3-D Net, Warp Morph, False Color, Pseudo Color, Pixelize, Dither, palette tools. Page 2 (the >> button at 594,490, and it stays on the page you left): Asterize, Annular, Make Shine, Point Cellular, Line Art, Edge Line, Contour Line, Posterize, Solarize, Shear, Melt, Lined, negatives, Blue-Print, Geographic, Shadowed Elev, Grad Fill, Color Deriv.
- **Geometric**: Swirl, Radial Wave, Dome, Caricature, Mirror, Motion Blur, Explode, Spiral Blur, Wave Distort, Zig Zag, Droop, flips, Rotate, Perspective, Roll.
- **Filters**: Blur, Sharpen I to III, AntiAlias, Smear, High Pass, Low Pass, Thicken, Thin, Remove Feature and other repairs.
- **Standard Adj**: Hue, HSV Set, Contrast, Brightness, Gamma, Colorize, Color Balance, Antique, Color Set and more. **R,G,B Corr** for each colour.

`s.effect('Special F/x','Asterize','oval',[(520,90),(560,122)],sets=['Four Star'])` does one from start to finish. `sets` is a list of slider and value pairs or button names. Before and after pictures are in `shots/fx/`; times and marks are in `features.md`.

Settings worth knowing:
- **Lightning**: draw a line from start to end (freehand or two points). Presets: Summer Storm (blue white, the best), Gamma Burst, Fibrous, Wind Storm. Seed gives a different bolt. Branch, Zag, Width, Glow.
- **Fire**: draw the line it burns from. Flames rise above it. Candle is one tall smooth flame, Torch is ragged and the best, Forest and Logs are small, Oil Wick is a wavy yellow one. Len and Seed.
- **Asterize**: an oval, or its middle and size. Four Star, Hex Lens, Oct Lens, Solar Flare, Sparkle, Vert Glare. Colour, arms, width and rotation.
- **Water-Color** 50 is very mild. **Oil** has no settings. **Relief** gives a grey picture. **Droop** leaves black holes and looks broken.

## 6. Several pictures

- The **primary** is the one shown and worked on. The **secondary** is what Compose and the rub modes take from. The **brush** and **blend** pictures are the other two jobs a picture can have. Any picture can be given any job in Buffers.
- **Cutting out**: Process > Clipping > Clip Region, draw round it, name, Done, then what it's for. `s.clip('oval',[(240,280),(350,400)])` makes it the secondary, with a mask of its own shape.
- **Compose** (`s.compose('Linear','Combine',None,[(80,330)])`):
  - *Combine* puts it down at its own size, with its middle where you click. The mask is respected.
  - *Merge* and *Place with Anti-alias* squeeze the whole secondary into the area. Place is smoother.
  - *Rub-Thru* shows the secondary through the area as if it lay underneath at full size.
  - *Emboss* and *Punch* press its outline into the picture. *Algebraic* adds and subtracts the colours.
  - *Controls > Shadow Enable* gives it a shadow (angle, length, strength). It stays on.
  - *Perspective* turns and tips it, by numbers or by grabbing the outline.
- **Warp Morph** (Process > Special F/x): two grey copies of the picture. Click the mode button until it says Add Points, click points on the left one, then drag the same points on the right one to where they should go. Put points around it to hold the rest still. **Set Controls first: it makes a 96x60 picture unless X Res and Y Res are changed.** Then 1 Frame, type the last number (15), Return. 0.9 seconds at 640x400. It makes a new picture.
- **Morph** (Compose > Morph) turns the primary picture into the secondary. It works the same way and with the same points, but its Set Controls panel is laid out differently: X Res (553,465) and Y Res (617,465), and the big box above is a curve that a stray click changes. 1 Frame with 8 of 15 gives the halfway picture: 1.2 seconds at 640x400. With only a few points it looks like a cross-fade, so put points round both outlines. Film strips and sequences **(manual)**.
- **Which picture goes where** is asked after every load, cut-out and morph. In `studio.py` it's `target=`, by the first line of the button: `'New Buffer'` makes it the primary, `'New As Secondary'`, `'New As Brush'`, `'Replace'` writes over the primary.
- **Two kinds of mask.** Process > Mask only remembers an area, to use again with the "same area again" icon or to save with Save Mask. An *image mask* belongs to a picture and says which part of it counts: Clip Region with anything but a rectangle makes one, and so does text **(manual)**. Buffers > Select Primary shows "Has Mask".

## 7. Saving

- File I/O > Set Save Type, scroll the list down to "**PMBC exact file writer**", Done. It stays set until the program is closed.
- Save Image File. If several pictures are loaded it shows them and asks which, and **the first in the list is the one chosen at the start, not the current one**. Look at the name in the panel before pressing Select. Then it asks for a file name. Give the whole path, for example `SYS:name.pmbc`. `im/` on the emulator machine is `SYS:`.
- `s.save('SYS:name.pmbc')` does it all and checks the name, 3 seconds for 640x400 once the name is given. It refuses if two loaded pictures have the same name. `s.load('SYS:name.pmbc')` loads one, 1 to 3 seconds, and complains if the program couldn't.
- By script: `echo 'RX S:save.rexx SYS:name.pmbc' | ./r './go.sh'` saves the current picture without any panel.
- **Checked**: a picture saved as PMBC from the panel, loaded and saved again gives the very same file, and it has exactly the same pixels as the one the program saves as 24-bit IFF. A picture saved by script also has exactly the pixels of the one it was loaded from (`verify.py`).
- **A picture with an image mask is saved with its mask, but Load Image File then says "Image file type unrecognized".** The file is good: `load.rexx` reads it into a picture of the same size, and so does the Pillow plugin. So don't save a cut-out as PMBC in front of the camera and expect to load it again. A finished picture has no mask and is fine.
- It also saves IFF 24-bit (tried), TRIM, GIF, JPEG, TIFF, Targa, PCX, BMP and more **(only seen in the list)**.

## 8. What goes wrong

- No crash and no guru in about three hours of use, apart from the emulator settings above.
- A click is sometimes lost just after a panel changes. The library notices and clicks again.
- File requesters remember the last name, and typing adds to it. Clear the field first. Clicking a drawer in the list goes into it.
- The image path in Setup is put in front of every name for script loading, so `SYS:x` becomes `SYS:SYS:x`. Loading by panel fills it in again. Don't press Save Defaults afterwards.
- In number boxes, click at the right-hand end: if you click inside the number, only half of it is cleared.
- In a warp, pressing Return in the frame box starts it at once, without Done.
- Leaving the warp panel asks whether to save the points.
- A script command that fails gives nothing back and the next undo brings back the effect before it. Undo only after something has really changed.
- Pictures stay loaded until they're killed in Buffers. Memory (128 MB) never ran short. The list shows twelve at a time and has to be scrolled after that.
- The arrow can't be seen when it's right at the right edge, so the library loses it there. Keep x below about 625.
- Undo is one step only, so save a copy before anything risky.

## 9. How long a drawing takes

The practice drawing (`practice.py`, `practice.pmbc`, `shots/practice-screen.png`) at normal mouse speed, one complete run:

| Step | Seconds |
|---|---|
| new 640x512 picture | 32 |
| sky: make a gradient, set the fill, fill | 52 |
| ground: brush, fill mode, 7-point curve | 48 |
| stem: brush, 8-point curve | 37 |
| airbrush shading, 2 strokes | 41 |
| cap: second gradient, radial fill, 10-point curve | 67 |
| 5 ovals | 47 |
| airbrush shading, 1 stroke | 40 |
| grass: fade-out brush, 13 strokes | 57 |
| star, fire, oil (an effect each) | 40, 31, 26 |
| save as PMBC | 36 |
| **all of it** | **9 min 13 s** |

Nearly all of that is moving the mouse and working through panels: the program answers a stroke or a fill in under a second and an effect in 0.3 to 3 seconds. Most of each step goes on setting up the brush, gradient or fill mode, so draw everything that shares one together. An earlier run took 8 min 41 s.

What to do better than the practice drawing did: airbrush strokes go over the edge of the shape (the stem's shadow), and Torch has a blue base that looks cut off on open ground unless something covers it.

## 10. Not tried

Film strips and multi-frame sequences, macros, onion skin, the rub-through draw modes, palette mapping, the blend picture, CMYK and Scientific, printing, Super72 screens, and saving in anything but PMBC and IFF.
