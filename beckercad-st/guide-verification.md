# Guide verification

Retests used Abacus US-1.29 in a fresh Hatari 2.6.1 session with EmuTOS 1.4 and ST High. The positions below refer to the 640 × 400 guest screen.

## Trim Line at Circle

Made a circle centered at (300,170) with a 53-pixel screen radius. Drew a horizontal line from (170,170) to (407,170), crossing the circle twice. In bar 2 selected the seventh icon on the lower row. Picked the circle at (300,117), then the horizontal line at (186,170). The horizontal geometry was unchanged. Picking the circle and then a point between the two crossings also left it intact. [Two-crossing attempt](screens/guide/trim-two-crossings.png)

For a line crossing the circumference once, drew a diagonal from (382,250) to (315,183), with one endpoint in the circle. Picked the circle at (300,117), then clicked the outside part of the diagonal at (356,224). The line ended at the circumference near (339,207). The portion inside the circle was gone. [Before](screens/guide/trim-outside-before.png) · [After](screens/guide/trim-outside-after.png)

Drew a second diagonal from (220,95) to (285,150) across the upper-left part of the circle. Picked the circle at (300,117), then the inside part of the diagonal near (277,144). The portion from the circumference to the inside endpoint remained and the outside portion was removed. [Before](screens/guide/trim-inside-before.png) · [After](screens/guide/trim-inside-after.png)

## Measured-plate tutorial and Item Selector

Drew the printed recipe using the four separate Tab point entries. **Auto** on the upper edge displayed 110 and **Diameter** on the right of the circle displayed 30. **Save as…** saved `B:\PLATE.CAD`. After Hatari exited, mtools extracted it and the reader found seven objects. The four stored line endpoints agree with the specified corners, the center is (95,73) mm with radius 15 mm, and the last two records are a linear dimension and a diameter.

A fresh Hatari process opened the file from B:. Double-clicking its row in **ITEM SELECTOR** opened it directly. It briefly showed the named sheet blank with Layer 0 during the load. The final reopened view confirmed the original geometry, labels and Layer 1. **Layers → All on** was selected after the load. [Item Selector](screens/guide/plate-selector.png) · [Reopened drawing](screens/guide/plate-reopened.png)

## Macro tutorial

On a new sheet, entered the guide's four-line tray example in **Work → Interpreter**. F4 ran the code. F10, then Yes, returned to the sheet and exposed the expected three straight strokes. [Source in the Interpreter](screens/guide/macro-source.png) · [Drawing](screens/guide/macro-rendered.png)
