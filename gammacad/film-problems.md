# Problems found while filming

- **Fonts.** The font box in Wine 11 had empty lists, and the program dropped a name typed there. It asks for screen and printer fonts together, and Wine then finds none. `tools/fix-wine-comdlg32.py` makes a private copy of Wine's own `comdlg32.dll` that lists the screen's fonts. GammaCAD isn't changed. For the film, the box saw a folder with only Arial, Times New Roman and Courier New, besides Wine's own fonts.
- **Clicks land on fills.** With the window drawn over the green cab, a click on its edge picked what was underneath. Layers has a Lock button, and nothing on a locked layer can be picked. The film locks ENGINE before it draws on top.
- **Clicking a slanted line doesn't pick it.** With the grid snap on, the click moves to the nearest dot, which isn't on the line. Turn the snap off and drag a small box over it.
- **Insert symbol** needs a click on the file in the list, or the whole name with `.sym`.
- **"The document has been changed" comes up after only looking.** Changing the view is enough. Return answers Yes and saves over the file, so press N. This saved over some copies of our test drawings once.
- **Zoom page on `settings.gc1`** says "Grid too dense to display". Look at it in the view that it opens with.
- **The hint line at the bottom changes fast** when steps are sped up, over three times a second. The film shows a new hint only after it has stayed for a third of a second of film.
- **Arrow heads.** Any drawing with dimensions gets a copy of the program's `D_ARROW.SYM`. The help says that you can put your own in its place, so the film and `drawings/` have a plain triangle of ours. For a drawing that already has the other one, use Modify > Redefine symbol.
- **Printing to a file** gave no file, so there are no printed pages.

## Not sure

- The bitmap in `drawings/bitmap.gc1` shows upside down against `check.bmp`. The rows are stored in the same order as in the BMP file. I haven't compared this with Windows.
