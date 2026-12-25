# PV Elite demo (1995): how to work it

PV Elite draws and calculates pressure vessels from parts that you pick and measures that you type. This is the maker's demo for DOS, version 1.0, © 1993, 1995 COADE Engineering Software. Its setup program says "Version 1 6/95".

- Everything here was tried on the real program, except lines marked **[read only]**.
- Positions on the screen are in its 640x480 pixels, with (0,0) at the top left.
- Pictures are in `pictures/`, the feature table is `features.md`, sizes and times are in `size.md`, and the test vessels are listed in `drawings/list.md`.

## 1. The copy

- `fea_str/pvdemo.exe` on the CD-ROM "ASME's Mechanical Engineering Toolkit 1997 December", DiscMaster item 5610. 1,272,929 bytes, sha256 `d230a88bc83d12646e6d8074129824d3e6c601b06776607229a4ae49b9dc3962`. It is a zip archive with 45 files, 3.2 MB unpacked.
- There is no licence text in it, and no statement about copying. `NOTES.TXT` lists what the demo leaves out. The program shows "PV Elite Demonstration Copy" as the licensee.
- It has no time limit that we met, and runs with today's date. Reports show the year as `**`.

### What the demo changes

From its `NOTES.TXT`, compared with what it did:

| Value | Notes say | Seen in the reports |
|---|---|---|
| Wall of every part | 0.5375 in | 0.5375, also for a skirt that was typed as 0.75 |
| Corrosion allowance | 1/16 in | 0.0625 |
| Pressure inside | 22.5 psi | 22.5 |
| Pressure outside | 12.5 psi | **12.25** |
| Density of liquids | 0 | weight of the liquid 0, no liquid pressure. The echo of the input still prints the typed 62.4 |
| Making walls thicker by itself | off | the boxes can be ticked. What they do wasn't tested |
| Detailed sums for nozzles, base ring, flanges | off | no such reports appeared |

**Only the calculation uses these values.** The picture, the forms and the saved file keep what was typed. The temperatures and diameters in the reports are the typed ones too.

Three things in the Utility menu aren't in the demo: System Check, Make Unit File and Edit Material each say that their program can't be found.

## 2. Setting up

On the emulator machine, in `~/tmp/pv-elite-learn`, on hidden display :411. DOSBox-X, with the program's folder as part of drive C. From the same folder here:

| Do this | What happens |
|---|---|
| `./up 'cd pvdemo;set pvelite=c:\\pvdemo;demo'` | starts the PC and the program. It opens the last vessel by itself |
| `W=170 ./py 3 < script.py` | runs a script there with the commands of `pvlib.py`, then fetches the pictures that `shot('name')` took |
| `./k k:Return p:a` | keys and pictures one by one |
| `./k r` | reads the text screens: the calculation and the reports |
| `touch stop` in the folder there | stops it all |

- A new session's first job starts with `click(); home()`. The first click only gives the mouse to the emulator, and `home()` pushes the pointer into the corner, so that its place is known.
- After any text screen, call `home()` again. The program puts the pointer back in the middle.
- Between jobs the emulator is frozen, so it uses no processor time.
- Restart after about eight vessels. See the traps.

## 3. The screen

Three pages, on buttons and in the Input menu:

| Page | For |
|---|---|
| **Build** | a row of pictures of the eight parts. Click one and it's added |
| **Define** | the measures of one part, with the vessel beside its ruler |
| **Heading**, **Global**, **Wind/Seismic** | texts for the reports, and values for the calculation |

The picture is to scale and always fits the window. Its ruler is in feet, or in the chosen unit. Zero is the first joint. Standing vessels have it at the right, lying ones underneath. The part being worked on is light, the others are darker. There is only this one view, from the side.

`Zoom` shows the chosen part and its neighbours, with the joint numbers at the ruler. The button then says `Whole`.

## 4. Building a vessel

1. File, New. Clear the `*.pvi` in the name box, type a name, Return.
2. On the Build page, click a head. The first part asks for defaults: diameter, length, wall, material. They hold for all later parts.
3. `Flip` now, if the vessel should lie. This only works while there's one part.
4. Click shell, cone, head and so on. Each goes on top of the last one, or to its right, and takes over its diameter.
5. A head at the end comes in the wrong way round. `Flip` turns it.
6. `Define` shows the numbers. Page Up goes to the next part, Page Down to the one before, or click a part in the picture.

**Fields.** A click puts the cursor in a field but doesn't select what's in it, so clear it first. The arrow keys go to the next field with everything selected, and typing then replaces it. Return takes the values over and redraws the picture. The fields below, for the kind of part, need `Update`.

**Insert** adds a copy of the part after it, with 0 for its upper joint. Type a free number there, such as 35, before doing anything else. **Delete** asks first, and joins the numbers again.

**Share** copies wall, corrosion, wind multiplier, material, efficiencies, pressures and temperatures from this part to a range of others. It leaves out diameters.

**Mat** picks a material: a group first, then a name from a list, then its data with OK.

### The parts

| Part | What it needs besides diameter, length and wall |
|---|---|
| Shell | nothing |
| Elliptical head | head factor. 2 is the usual one |
| Torispherical head | crown and knuckle radius. It fills in the diameter, and 6 % of it |
| Half sphere | nothing |
| Cone | diameter at the far end. It fills in one that widens at 30 degrees, so nearly always change it. Fill in the cone length too, in inches, even though the length in feet is already above. The picture doesn't need it, but Analyze does |
| Flat head | attachment factor |
| Flange | outside diameter, thickness, hubs |
| Skirt | diameter at the foot, base ring. `Y` at the top ring opens a form for that and the gussets |

The length of a head is only its straight edge.

## 5. Hanging things on it

Click the part, then `Detail`. The window shows how many of each kind it has. A right click on a thing in the picture opens its form straight away.

| Kind | Fields besides a name and the distance |
|---|---|
| Ring | inside, outside, thickness, material |
| Nozzle | size, class, grade, angle, blind flange, schedule, weight |
| Lugs | diameter at their middle, height, width, weight, number |
| Weight, For/Mom | pounds; three forces and three moments |
| Platform | start and end angle, wind area, weight |
| Saddle | width, height, angle, plate, wear plate. Only on lying vessels |
| Tray | number, spacing, weight, liquid |
| Legs | distance from the wall, number, length, steel profile from a list |
| Packing, Liquid | height, density |
| Insulation, Lining | height, thickness, density |

- Distances are from the lower or left joint of the part, in feet.
- `Next` adds another of the same kind. Opening the kind again shows the first one.
- `Full`, on packing, liquid, insulation and lining, fills the whole length of the part.
- Angles: standing, 0 is at the right and 180 at the left. Lying, 0 is on top and 180 underneath. 90 and 270 are both drawn on the front.
- The picture draws nozzles only at those places. 45 comes out at the right, and 90 and 270 look the same.
- On a head, a nozzle's form asks for an "Offset from Element CenterLine" in inches instead of a distance in feet. The nozzle moves that far from the middle, to the right at 0 degrees and to the left at 180. On a cone it sticks out level.
- A distance that lies outside the part brings up "The detail will be allocated outside the current element", and the field goes back to 0. The FROM and TO in the bottom line say where the part is, so subtract FROM from the height you want.
- In a lower head, liquid and insulation can start in the curve, with a negative distance. `Full` fills in the right one, such as -1 ft and a height of 1.25 ft for a head of 48 inches. That also tells how deep a head is.
- A blind flange can't be seen.

## 6. Units

Utility, Set Unit, then the folder `system`, then `mm.fil`, `si.fil` or `english.fil`, then OK. A table shows all the units, and OK takes them. The numbers in the fields and the ruler change, the vessel doesn't.

- MM: everything in millimetres, kPa. The ruler counts in hundreds.
- SI: lengths in metres, diameters and walls in centimetres, bars.
- After a change, 0 F shows as -17.78 C.

## 7. Calculating

Analyze, Analyze. The screen turns to text, and shows a page of results for each of about 17 steps. `C` or Return goes on, `N` runs through without stopping, `Q` stops. A lying vessel on saddles gets a step of its own, "Horizontal Vessel Analysis". Running through took about half a minute.

If the list has only "Vessel Element Error Checking" in it, nothing was calculated. That report says why, such as "Cone Length and Cone Angle are both 0.0".

`Error Check Only` looks for missing or odd values.

The list of reports comes next:

| Key | Does |
|---|---|
| Up, Down, Enter | choose and mark reports |
| F3 | where to: screen, printer or a `.LIS` text file |
| F1 | makes them |
| F5, F6, F7, F8, F10 | print width, printer, page numbers, page layout, first page |
| F2 | throws reports away **[read only]** |
| F4 | "Exit to OS": ends the program and leaves you at DOS. After F1 has put a report on the screen, F4 goes back to the drawing instead |

`Reveiw` in the Output menu opens the same list later.

## 8. Pictures and prints

| Output menu | Gives |
|---|---|
| Print Graphics | the vessel and ruler as lines, on an Epson printer, with the file name and date |
| Print Screen | the whole screen on the same printer, with the colours as black. It took about 20 seconds |
| Dump Graphics to PCX | 640x480, black on white, the vessel as lines, with ruler, name and date |
| Dump Screen to PCX | 640x480 in 16 colours, the whole screen |

There's no DXF, no plotter output, and no other drawing format.

## 9. Traps

- **New** refuses a name that exists, and asks each time about saving the old vessel.
- **Clear the name box** before you type. `*.pvi` stays in front otherwise, and the program says "Invalid Filename!".
- **After about ten new vessels** the program can't open files any more ("Too many open files"). Save, leave and start it again.
- **A number outside its range** brings up a red window. The bad number stays in the field, and nothing else works until the window is closed and the number is right. Forces can't be negative.
- **Changing a diameter** doesn't change the parts next to it. The picture then has a step in it.
- **Clicking a node number** and then going elsewhere can say that the number is already used, again and again, until the program is started afresh.
- **Cancel** in the toriconical form leaves the `Y` in its field.
- **Escape** doesn't close the forms. Use Cancel or Alt-C.
- **The outer pressure is 12.25** in the reports, not the 12.5 of the notes.
