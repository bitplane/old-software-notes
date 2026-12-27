# Thinking2D startup check

The local Simtel collection contains two Windows archives under DiscMaster item 10267.
Both ZIP checksums match the workshop records.

| Archive | Identification in the package |
| --- | --- |
| `thk2d301.zip` | Thinking2D 3.0, with an InstallShield setup, HTML help and nine .2d samples |
| `think2d.zip` | Freeware in the readme, with a directly runnable executable and six .2d samples |

Both executables are 32-bit Windows programs called `2DCad.exe`. The 3.0
help names Windows 95, 98 and NT. Its text is dated 2000. The 3.0 executable
and ZIP entries carry 1998 timestamps, which conflict with the help's date.
The freeware executable is dated March 2000.

The 3.0 order form calls it shareware, the licence file grants noncommercial
use, and the help advertises a 30-day trial. These are claims in the supplied
texts. The freeware readme gives no time limit.

## Save and reopen

The 3.0 About box identifies it as shareware. The program started without
the installer by running `2DCad.exe` in the unpacked folder. No key or
registration prompt interrupted the test. Actual expiry was outside the
test. The historical project address shown by the older copy no longer
returned a site during the check. The public listing found was for
freeware 2.0. [Thinking2D 2.0 listing](https://www.softpedia.com/get/Science-CAD/Thinking2D.shtml)

3.0 saved a line and rectangle together. After a full application exit
and restart, **File → Open** opened the file. **Last Step** showed the
line, rectangle and centre mark. The screenshot in
`testdata/pictures/line-box-reopened.png` records that view. The 3.0 build also
opened a shipped drawing. The other executable identifies itself as
2.0. It opened its own shipped drawing and our 3.0 line-and-box file.
Saving the latter under another name in 2.0 produced identical bytes.
3.0 also opened that copy after a restart.

The Save As chooser offers `.2d` and All Files. There is no separate
CAD export command in the File menu. The tool tip for Copy to Clipboard
offers a bitmap of the client area. No bitmap was retrieved from the
Wine clipboard. Print and Print Preview appear in File.

## Drafting features

The main menu offers lines, rectangles, ellipses and circles, arcs,
chords, pies, fills, pen patterns and measured lines. The toolbar also
has text placement, Bézier and sine-like curves, zoom and drawing
history controls. The unusual features in this catalogue are the
persistent step-by-step drawing order and the Knuckle Joint design
command. The latter drew a side view with centre lines from one load and
three stress inputs. The test checked the drawing operation.

The test files cover the native object types exercised here, including
the two curve tools, lettering, measured lines and controlled pairs
for pen style, colour and fill. The format reader also reaches the
end of every shipped 3.0 sample. See the guide, the fixture README
and the format notes.
