# Varkon 1.15B: how big it is, and how long the film should be

## In short

**One film of about 6 minutes.** One drawing with one number in it that's changed at least twice on screen. It earns its place because no other program in this series does that.

## Counts

| What | Number |
|---|---|
| Menus | 124 |
| Entries in them | 310 |
| Functions behind them | 184 |
| Buttons beside the drawing | 14 |
| Kinds of object in the files | 16 |
| Routines of the language that we compiled | 110 |
| Library modules that come with it | 153, mostly for editing and DXF |

The program is 1.3 MB and the whole package 4.2 MB. We used about 30 of the functions by hand. Most kinds of shape were only made by program.

**Must be shown:** a parameter with its prompt, a line that uses it, a dimension tied to a shape, Run after a change, the program that Varkon wrote, a loop typed in the editor, a part used more than once, Hide or Shade, a second change.

**Worth it:** the eight views, Delete refusing to break a drawing, a Listing after an error that was made on purpose.

**Leave out:** DXF, plots, drafting mode, system data, conic surfaces.

## Times

Measured with a second's pause after each click, and typing at about 50 letters a second in boxes.

| Step | Seconds |
|---|---|
| Four lines with typed positions | 64 |
| Change a parameter, Run, look | 15 to 20 |
| Loop for the holes, typed slowly | 25 worked out, 8 measured at machine speed |
| Compile and draw after `:wq` | under 2 |
| Shade 48 faces | under 3 |

A flat drawing of ten lines from the menus is about three minutes. That's too slow for a film, so draw a few lines by hand and type the rest.

It never crashed, in more than 100 starts. An error in a program stops the run cleanly.

## What looks good

- The shaded shelf unit going from five openings to three. See `pictures/`.
- The program text beside the drawing, each line with the number of its shape.
- Thin black lines on white at 900 x 760. They stay readable in a video.
- Drain holes that share themselves out along the tray.

## What looks poor

- Circles with few corners. Raise the curve accuracy under graphics, misc *(not tried)*.
- The small grey menus far from the drawing. Move them next to it.
- Shading in 256 colours has a dot pattern. Zooming in on it isn't kind.
- Vi. Many viewers don't know it, so say what's being done.

## Subjects for a film

Each asks for one number and answers a question. None is in the list of reasons already used.

1. **Shelves for a pantry, for jam jars or for the tall jars of beans.** How many shelves fit between the floor and the beam, and what's left over? The jar's height is the number. The practice piece is already this, shades well, and the last drawing is one to saw from. This is our first choice.
2. **A steep stair to a loft hatch.** The joiner knows the height only to a few centimetres. How many steps come out, and is any too high to climb? Change the height, and the steps, the angle and the length follow.
3. **A balcony railing.** Children live there, so no gap may be over 100 mm. How many bars for this balcony, and for the one next door that's 40 cm longer?
4. **A funnel for a cider barrel, cut from a sheet.** The flat pattern is an arc worked out from the two openings and the height. Does it fit on the piece of tin that's there? Make the spout narrower and see.
5. **A coat rail for a school corridor.** Hooks at an even distance for 24 children, and then for 31, screwed only where the wall has studs.
