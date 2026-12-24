# Hullform: raw notes

Version 3.28A for DOS, from 1990: the program and its other files are dated 3 November 1990, except `UPGRADE.TXT`, which is from 1995. The manual in the same package says 2 February 1991 on its first page. The title screen has no year. Run in DOSBox-X as a 486 with VGA. Everything here was seen in the program unless it is marked *(read)* or *(not tried)*.

## Which version

| Version | From | Terms | Saves? |
|---|---|---|---|
| **3.28A, DOS** | DiscMaster item 10847, `disc2/cad/hullf328.zip` | "public domain software", may be passed on freely, whole and without charge | **yes, everything** |
| 6, DOS, demo | the same disc, `hullf632.zip` | for evaluation only, not for design work | no: Save, Save as, F2, DXF, plots, offsets and tables all say "demonstration version" |
| 7.09, Windows, demo | item 820, `cad/hullf709.zip` | its own description says that saving, printing and copying are turned off | no *(read, not run)* |

None of them needs a key. **3.28A is the one to use**, as nothing else can save. The 6 demo is still good for one thing: it opens the hulls of version 3 and can shade them.

## Starting

`HULLFORM`, then any key. The first time, press 5 for the configuration, or the pictures come out in CGA:

1. Graphics Setup: 4 (PC-VGA), then 0.
2. Units: 1 m and kg, 2 m and tonnes, 3 ft and lb, 4 ft and tons. Return keeps the one shown.
3. Folder for the hulls. It asks again until Return is pressed by itself.
4. Direction of heights: upward or downward. Any letter and Return changes it.
5. Specific gravity of the water, 1.025 for sea water.
6. Save the settings: Y. Return alone means no.

It is worked with numbered menus and Return. Return by itself goes back one menu. No mouse. There is a single-letter menu in the drawing screens, without Return.

## Menus

**1 Hull data:** 1 input, 2 write, 3 read a curved waterline, 4 write waterline offsets, 5 write section offsets.

**2 Change hull lines:** 1 add a section, 2 delete one, 3 edit one, 4 add a hull line, 5 delete one, 6 smooth, 7 the line the stem fits to, 8 rescale and convert units, 9 re-section, 10 delete the hull.

**3 Plot:** 1 perspective, 2 all three views, 3 plan, 4 end, 5 side.

**4 Calculations:** 1 heel, 2 pitch, 3 displacement, 4 and 5 centre of mass, 6 waterline, 7 float at the given weight, 8 work out the weight from the waterline.

**5 Configuration.**

## How a hull is described

Sections across the boat, from bow to stern, and up to 6 lines along it. Line 1 is the top edge, the last one the keel. Each section has four numbers for each line: distance from the middle, height, side control and vertical control. The controls shape the curve above the line. Vertical control 1 is a straight side with a corner, 0.5 a plain round bilge, 0 to 0.1 a flat, round bottom at the keel. Line 1 has controls too, but nothing uses them.

**The first section is the stem, seen from the side.** Its distances go forward. It is the thing that goes wrong first: a box with a full first section grows a pointed bow. For a flat front, make a stem with all distances 0 at -0.001, and the first real section at 0.

## The quick way to a boat

Used for the practice boat (`drawings/SKIFF.HUD`), and it took 2 minutes 20 at normal typing speed:

1. 2, 1: add sections at 0, 2.2 and 4.2. Each time the program draws a guess. Q, then Y.
2. 4, 2: a line between 1 and 2. Then 0.
3. 3, 1, number, 4: type the numbers of each section, such as `2.1 .5`.
4. Save, and look at it with 3, 2. It has straight sides.
5. 2, 9, Return, 1, 11, 3: re-section to 11. The lines become smooth curves.
6. Look again. 4: weight, centre of mass, 7.
7. Perspective: azimuth 35, viewing position 90 and 300, then 10.
8. 1, 5: the offsets for the builder.

## Entering things

- Numbers of a section: `n.m value`, with a space or a comma. `0.0` is the section's position.
- Lists of sections: `2:8`, `1,3,5` or `1:4,7`.
- `Value` in the smoother wants both numbers with a comma, `5,-.15`. One number gives "SYNTAX ERROR".
- Add a section asks for a position, X stops.
- Edit by position only takes a place within 0.1 m of a section.
- Adding a section at a position that is taken asks as usual, and then doesn't add it. 0.001 further is fine.
- The manual says that lines lying on a line move with it. That didn't happen when a number was typed: line 3 stayed where it was *(not tried with the arrow keys)*.

## Section picture

Top line: `lin-no Offset Contr Follow Doub Half Redr arrows Also Quit`. Press a line's number, then O to move the point, C to move the control point, or F to slide the point along the curve. Arrow keys move it by D, which starts at 0.04. D doubles that and H halves it. Old curves stay on the screen until R. A draws other sections too. The curve at the right is the curvature. The line WL is where the water was at the last calculation.

## Smoothing

Choose the line (1), then what to smooth: 2 distance from the middle, 3 height, 4 and 5 the controls, 6 the angle to the line above. The top half shows the line along the boat, with the sideways distance growing downward, and the lower half its curvature.

- **Smooth:** give the sections to let go, and a batten is laid through the others. Then how much of it to take: 1 is all, 0 none.
- **Pull:** a section number, then up and down. Q ends it.
- **Value**, **Follow** (like Pull, but the curve above keeps its shape), **end-Curve** (0 straight ends, 1 keeps the bend), **Ignore**, **Also**, **Redraw**, **Quit**.
- After the angle, a menu asks which line should move, and which way.

Changes are made at once. There is no undo, so save first.

**After changing one section of many** there is a kink beside it. For the film's boat, a wider transom at section 12: S, `8:11`, 1, for the distance and height of line 2 and the height of line 3. Before R, the old and the new curve are both on the screen.

## Drawing

Options 2 to 5 ask for sections, diagonals, buttock lines and waterlines. The bow is at the left in the plan and side view. In the end view the front half is at the right and the back half at the left. One colour.

Perspective has three colours: yellow for the hull lines, green for the sections, red for the waterlines. Only the top edge is on at first. 7, 8 and 9 turn lines, waterlines and sections on and off. It keeps its settings, so a second view is one number. The viewing position is a height and a distance: 14 and 22 is close to a boat of 12 ft. Azimuth 0 with 0 and 60, waterlines on and 10 degrees of heel shows a lean best. The waterlines start at the current waterline.

## Calculations

Option 7 floats the boat at the typed weight, with 21 results on one page. Option 8 takes the waterline, and **replaces the weight and the centre of mass** with what it finds.

Checked: a box of 4 x 1 m with 0.2 m in the water gives 0.800 m³ and 820.1 kg. In feet, 10 x 3 x 0.5 gives 15.001 cubic feet and 961 lb.

## Output

- Section offsets and waterline offsets, as text, to a file or `PRN`. With feet as the unit, the section offsets come out in feet and inches. Waterline offsets print a stray number after the last question and wait: press Return, then give the name.
- For plots, pick the device under Graphics Setup and give a file as the port, by 11. **The name can only have 12 letters**, folder included. `OURS\DING1-3V.PLT` became `DING1-3` without a word. Tried: HP plotter, Tektronix (once, with an error message, but it wrote the file), Epson, IBM, C. Itoh.
- Go back to 4 (VGA) afterwards, or the next picture goes to the file as well.
- No DXF.

## Traps

- **Heel and pitch stay** when another hull is opened. A curved waterline doesn't. A box showed a pitch of -0.52 degrees from the boat before it. Set 1 and 2 to 0. They also go into the perspective, and pitch into the three views and the plot, where the water then slants. The offsets and the saved hull are the same with or without. The height of the water isn't kept: it was at 0.4 ft each time one of the film's three hulls was opened, until the boat was floated.
- **Return at the main menu means exit.** It does ask. It doesn't say that the hull isn't saved.
- A corner of the hull exactly on the waterline can give nonsense. Our catamaran had 11 m² of water area instead of 2. Move the waterline a little.
- Converting to feet leaves the height of the centre of mass as it was.
- The weight is saved with one decimal. Use kg or lb for small boats.
- Re-section replaces the sections. The new ones only pass through the old shape where the old sections were.
- Saving over a hull asks first. Offsets aren't written over an old file at all: "CAN NOT WRITE TO THIS FILE". Plots replace an old file without asking.
- "FILE NOT READABLE" is a wrong name.
- After a picture any key goes on, also Return, which then counts as one step back if pressed twice.

## The demo of version 6

It has real menus, by mouse or Alt and a letter, and a form for a new hull with length, beam, draft and freeboard. Changes work, but nothing can be saved or written.

- Boxes: Tab goes to the next field, Return is OK, Escape cancels. A choice at the right needs Tab first, then its letter.
- File, Open: a version 3 hull opens as it is.
- View, Viewing position: 35, 90, 300. View, Shaded surfaces: Shaded mode. View, Full perspective: the boat in grey, about 3 seconds.
- Conf, Colours: the background is 27, a loud cyan. 63 is white.
- View, Animated image: 12 views were made, but the picture stood still. Not worked out.
- Alt+F, E is Erase, and it deletes the file at once once a name is given *(read)*.
- Also there, and only opened: plate development, stringers, tanks, drag, a sloping transom.

Its floating figures for the practice boat agree with version 3, to about 0.4% (wetted surface).

## Not tried

A real plotter or printer, CGA, EGA and Hercules, version 7.
