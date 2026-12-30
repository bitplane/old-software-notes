# Measurement, drawing settings and text

Checked with Abacus US-1.29, ST High 640 × 400. See [how-to.md](how-to.md) for the emulator and pointer controls. The reference is the Abacus May 1989 manual, printed pp. 4-75–4-82 and 4-87–4-94, with US-1.29 changes documented in the system disk README.

## Measure → Parameters

**Ctrl+M** opened **Measurement parameters**. Closing its small top-left box committed the changes. The [factory dialog](screens/settings/measure-parameters.png) shows Scale 1:1, Unit Off, Precision 1.0, Millimeter, Inches/Feet display fractional and Arrow. The other precision choices are 1, 1.00 and 1.000. Units are Millimeter, Centimeter, Decimeter, Meter, Inches, Feet, Yard and Fathom. End marks are Arrow, Line and Point.

Clicked the displayed scale denominator, used Escape to clear, entered 2, then Return; the dialog showed [1:2](screens/settings/scale.png). The existing objects stayed at the same positions on paper. This setting is meant to represent a measured length at scale, while Page format sets the sheet and Zoom sets the view.

## Dimension commands

The measurements below were drawn on top of a simple baseline consisting of an L made from two lines and a separate circle. The default unit suffix was off.

| Command | Tried in US-1.29 | Capture |
| --- | --- | --- |
| Manual | Open the menu and choose Manual. Left-click two arbitrary points. Two points on the same horizontal produced 107.5, with a new measured segment and centered lettering. No separate anchor object was needed. | [Manual](screens/settings/measure-manual.png) |
| Auto (Ctrl+X) | Left-click the horizontal part of the L to label it above. It added extension lines and a dimension reading 112.4. Repeating with right-click added the same label below. | [Above](screens/settings/measure-auto.png), [below](screens/settings/measure-auto-below.png) |
| Diameter (Ctrl+O) | Click the circle at its right side. It drew a diameter line through the center and labeled it 53.4 with the diameter mark. The manual says the picked direction is rounded to a 15° multiple. | [Diameter](screens/settings/measure-diameter.png) |
| Radius (Ctrl+Q) | Click the circle near the bottom. It labeled the radius R 26.7 with text along the radius. The manual also describes radius measurements of circular arcs. | [Radius](screens/settings/measure-radius.png) |
| Special | Choose Special and click the upper-right curve of the circle. Move away and left-click the end of the leader. The result was R 26.7 beside a bent leader pointing to the circle. The manual also describes use on short lines. | [Special](screens/settings/measure-special.png) |
| Angle (Ctrl+W) | Click the vertical leg, then the horizontal one. The program placed a 90° arc at the common endpoint. The manual calls for picking the two attached legs counterclockwise. | [Angle](screens/settings/measure-angle.png) |

## Text

**Parameters → Text** (Ctrl+T) opens [Text defaults](screens/settings/text-defaults.png). The left column toggles Bold, Italic, Underline, Mirrored and Proportional. Angle starts at 0. The central column sets Cond., Normal, 1 1/2, Exp. or 2 1/2 width and Font 1 or Font 2. The right column offers 1.5, 2.5, 3.5, 5.0, 7.0 and 10.0 mm, or Choice. The factory settings were Normal width, Font 1, 3.5 mm, zero angle and none of the left attributes selected. The manual specifies 0.5–100 mm for the freely chosen height in Choice.

Set 10.0 mm and close the dialog. Click **TEXT** on the first tool bar, enter the working area and click where the first character belongs. The program drew the text as it was entered. Typed `TEST`, pressed Return, typed `LABEL` and then Backspace, leaving `LABE` on the second line. Escape ended entry and left both lines intact. [Running text entry](screens/settings/text-entry.png).

Manual pp. 4-5–4-6 describe Ctrl+U underline, Ctrl+P proportional, Ctrl+N normal, Ctrl+Z next font, Ctrl+K italic and Ctrl+S reverse direction during text entry. With the arrow manipulator, clicking a character is documented to offer deleting that character or deleting the entire line.

## Parameters menu

- **Page format** opens the families [Metric (DIN), Metric Oversize, Engineering and Architectural](screens/settings/page-format.png). A4 (297×210) Landscape was selected on the default sheet. Select the size and Landscape/Portrait independently and close the upper-left box. The A3 Portrait test reported [297×420 mm in System-Information](screens/settings/page-a3-portrait.png) with all 17 objects still present. The whole sheet was narrower in the fit view. This dialog has fixed presets and no margins or scale controls. Scale is under Measure → Parameters.
- **Utilities** (Ctrl+A) has [On and Off radios](screens/settings/utilities.png) for Coordinates, Size, Ruler, Invert and Crosshair, plus two numeric fields. Factory: Coordinates On, Size On, Ruler Off, Invert Off, Crosshair On, Grid 10 mm, Curve 10 mm. Clicking the radio for Invert reversed the whole program display. Ruler On put scales along the top and left of the drawing. Clicking each numeric field, clearing it with Escape, typing, and committing with Return changed Grid to 20 mm and Curve to 15 mm. The manual calls Curve the rounding radius. [Edited dialog](screens/settings/utilities-changed.png).
- **Screen setup** offers Measurement, Freehand, Hatching, Text and Line size On/Off. [Dialog](screens/settings/screen-setup.png). Turned Measurement and Text Off on TXTADD.CAD, closed the dialog and pressed F6 outside the page. The [redrawn screen](screens/settings/screen-hidden.png) kept the L and circle and hid all six measurement objects and both lines of text. Turning their visibility back on and redrawing made the annotations reappear. The US-1.29 README describes Line size as the line-width display switch during zoom. The toggles for Freehand and Hatching were inspected in the dialog.
- **Lines** (Ctrl+L) opens [Line defaults](screens/settings/line-defaults.png). Eight line patterns in the left column. The width choices in the right column are Hairline, 0.25, 0.35, 0.50 and 0.70 mm. Factory: top solid pattern and 0.35 mm. The US-1.29 README documents main number keys 0 through 4 for those five widths in order, and keypad numbers for patterns. The manual warns that thicker lines may appear solid in the editing display and still plot their specified pattern.
- **Crosshatch** opens the [Hatching dialog](screens/settings/crosshatch.png). Six patterns shown top-to-bottom: vertical, horizontal, rectangular grid, descending diagonal, ascending diagonal and diagonal grid. Click a pattern or its radio. Click Space, press Escape to clear the editable number, enter the desired distance and press Return. Changed the default vertical 5 mm to diagonal grid 7 mm. [Edited settings](screens/settings/crosshatch-changed.png). For the tested procedure to select a closed outline and apply the hatch tool, see [advanced tools](advanced.md#crosshatch).
- **Text** (Ctrl+T) and the TEXT button are documented above.
- **Save** gives [“Please select / Save parameters!”](screens/settings/parameters-save.png) with OK and Cancel. OK wrote a 207-byte CRLF file named `BCAD.PAR` beside the launched BCAD.PRG in guest C:, even though the drawing was on B:. A full Hatari restart [loaded it automatically](../testdata/settings/BCAD-PAR.png), with Pen 0.70 mm on the blank sheet and the next CAD selector initially on B:. The configuration also retained the selected dash pattern and 10.0 mm text choice.
- **Load** re-read `BCAD.PAR` directly with no item selector. On a view with inverted colors and rulers enabled, selecting Load restored white paper and removed the rulers. The open sheet stayed A3 Portrait. [Display after Load](screens/settings/parameters-load.png).

Original saved examples with cold-reopened screenshots are listed in [testdata/settings](../testdata/settings/README.md). The two scale files differ in just two bytes; line and circle coordinates are unchanged. The program applies the selected 1:2 scale again when the [scale file is reopened](screens/settings/scale-reopened.png).
