# Screen steps for the mud scraper

Use the maximized **640 × 480** Drafix window from [the setup](setup.md). Model points are in inches. Screen pairs give pixel positions from the top-left of the emulator's guest picture. The menu bar changes width when the current Edit or Draw group changes. Follow the labels if a menu moves horizontally. Leave some time between picks so the viewer can see the preview and the accepted point.

The Action Line is the first strip below the drawing. The plan uses **P** pick lists, **Grid-Point** snap and **Unlock** movement. Grid lock defaults to **0.5"** in both directions. The **Dial** at lower right shows the snapped model point while a point command is active. Confirm it before a critical pick if the window has been resized. Right click in the canvas once to finish a running tool. The same click while the left prompt is blank starts the previous tool again.

## 00:00–00:34 · Introduction

1. Dismiss the startup panel if it remains. Maximize Drafix with the top-right up-arrow if Program Manager is visible below it. The maximized menus are at y=27 and the Action Line is at y=435.
2. Use **Help → About** to show **Version 1.00, October 1989** while the narrator gives the name, platform and year. Dismiss the panel with a canvas click. **File → New** starts the take on an untitled grid. The full grate will appear at the end.

## 00:34–01:15 · Recess

1. Open **Edit→ → Setup → Limit…**. Set minimum X/Y to **-3**, **-5**, and maximum X/Y to **28**, **20**. These limits set up the view and leave space for labels. The text boxes accept ordinary numeric typing. Click **OK**, then **View → Limits**. Leave this view in place through the lettering.
2. With **P** on the Action Line, click the pen color at (45,435) and choose **Yellow**. Click the style at (111,435) and choose **Short Dash**. The pick-list rows are at about y=351 and y=303 respectively.
3. Choose **Draw→ → Polygon → Rectangle**. Pick the first two rows of the table. Move to the second corner and let the preview appear before accepting it. Right click once after the second pick.

## 01:15–01:52 · Rails

1. Open **View → Setup…**. Check **Grid OFF** at (350,238) and clear **Text Pts** at (350,310) if checked. Click **OK** at (236,395). Grid-Point stays active. This leaves the yellow recess easy to see while the Dial still shows half-inch steps.
2. Set color to **White** and style to **Solid**. Their pick-list rows are at y=415 and y=286. The current drawing submenu is **Polygon**. Choose **Rectangle** and pick the bottom rail's two corners, then the top rail's two corners. The tool repeats after each rectangle. Right click once when both rails are visible.

## 01:52–02:48 · The first bar

1. Set the pen color to **Cyan**, pick-list y=383. Open **Polygon → Pattern Fill…** and choose **Pattern Fill** in the Fill Method group at (168,226). Keep the preset diagonal swatch and click **OK**. The Action Line characteristic reads **Iron** when the polygon tool is active again.
2. Draw the first bar via **Polygon → Rectangle** using the two bar corners in the table. Cancel the repeated rectangle prompt with one right click.
3. Choose **Edit→ → Symbol → Create…**. In the Selection dialog click **Entity** at (208,118). Pick the cyan bar at (161,220), away from the rails. The bar highlights cyan. Right click once to return to Selection, then click **Create** at (250,378).
4. Type **SCRAPERBAR** and check **Save in Library**. Click **OK**, type **SCRAPER.SLB**, and click **OK**. With the supplied setup the library directory is C:\DRAW. Click **Yes** when asked to create the file. At **Select Symbol Basepoint**, pick the bar's lower-left corner **(2,1.5)**, screen (161,310).
5. The original polygon remains on the drawing after the definition is made. Choose **Edit→ → Erase → Last**, then **Redraw** at (471,453) if the old pixels linger. The unfilled rails and yellow recess should remain.

## 02:48–03:24 · Six instances

1. Open **Draw→ → Object → List Selection…**. Pick **SCRAPERBAR** if the preview is blank and click **OK**. The **Object** menu appears again. Click **Pt** directly in that open menu, around (232,107). The lower-left prompt must read **Pick object basept**. If the menu was dismissed, reopen **Object** and choose **Pt**.
2. Pick all six base points in the table, along the inner edge of the bottom rail. The white outline moves with the pointer before each pick and settles as a cyan hatched bar. Right click once after the sixth pick.
3. Open **Inquire → Symbol Count** and hold on **SCRAPERBAR (6)**. Click **OK** to dismiss the count.

## 03:24–04:17 · Dimensions

1. Change the Action Line color back to **White**, leaving the style **Solid**. Open **Edit→ → Dimension → Setup…**. Set **Text Height** to **0.65**, **Terminator Size** to **0.3**, and **Text Location** to **Above Line**. Keep **Display Units** checked. Click **OK** at (230,455).
2. Choose **Draw→ → Dimension → Horizontal**. Pick the width references and dimension location from the table. While it is still asking for the next first point, pick the gap references and location. Right click once to stop.
3. Choose **Dimension → Vertical** and pick the depth references and location. Right click once to stop. The drawing should show **24.00"**, **3.00"** and **14.00"**.

## 04:17–04:53 · Lettering and save

1. Use **Draw→ → Text → Setup…**. Pick **Block**, set **Text Height** to **1**, and keep angle **0** and aspect **0.6**. Click **OK**.
2. Choose **Text → Start Pt**. Type `LIFT-OUT MUD SCRAPER` followed by **two spaces** and **Enter**. The inline editor can drop the last typed character. At **Pick Pt**, click the title point in the table. Press **Esc** to leave the repeated text-entry field.
3. Return to **Text → Setup…**, set height to **0.6**, and click **OK**. Change the Action Line pen to **Yellow**. Use **Text → Start Pt**, type `DASHED LINE = 25 X 15 RECESS` followed by two spaces and **Enter**, and pick the subheading point. Press **Esc**.
4. Choose **View → Extents Active** and wait for the drawing to settle. Click **Redraw** at (471,453) if the screen is blank after the fit. With **File → Save As…**, keep **CAD** selected, type **SCRAPER.CAD**, and click **OK**. The configured drawing directory is C:\DRAW.

## 04:53–05:35 · Two checks and the finished view

1. The following positions use the fitted view from the preceding step. On the Action Line click **D:Key** at (550,435) and choose **2 Point** (y=415). Choose **Inquire → Distance**. Pick the yellow edge at **(0,1)**, screen (72,351), then the left end of the white rail at **(0.5,1)**, screen (81,351). Pause on **Distance: 0.50"**. Click **OK**, then right click once to leave the repeated distance prompt.
2. Click **In** at (518,453). Use the default **Box-Corner** zoom method. Pick screen (222,172) and (359,296) to enlarge the gap dimension between bars three and four. Hold on **3.00"** with the pointer clear. If needed, **View → Zoom Setup…** is where to choose **Box-Corner**.
3. Choose **View → Last**. Use **Redraw** if the drawing needs a refresh. Put the pointer in the unused lower-right part of the canvas and hold the finished drawing for the last line.

## Points in the working Limits view

Rows with three points put the reference points first and the dimension location third. Rectangle rows use opposite corners. At this view the origin is near screen (133,331), and one model inch is about 14.3 pixels.

| Pick | Model point(s) in inches | Screen point(s) |
|---|---|---|
| Recess, first corner | (0,0) | (132,331) |
| Recess, opposite corner | (25,15) | (490,116) |
| Bottom rail | (0.5,0.5), (24.5,1.5) | (140,324), (482,310) |
| Top rail | (0.5,13.5), (24.5,14.5) | (140,138), (482,124) |
| Bar source rectangle | (2,1.5), (3,13.5) | (161,310), (176,138) |
| Bar 1 | (2,1.5) | (162,310) |
| Bar 2 | (6,1.5) | (218,310) |
| Bar 3 | (10,1.5) | (275,310) |
| Bar 4 | (14,1.5) | (333,310) |
| Bar 5 | (18,1.5) | (390,310) |
| Bar 6 | (22,1.5) | (447,310) |
| Horizontal width | (0.5,0.5), (24.5,0.5), (12.5,-2) | (140,324), (482,324), (310,360) |
| Horizontal gap | (11,6), (14,6), (12.5,7.5) | (290,245), (333,245), (311,224) |
| Vertical depth | (24.5,0.5), (24.5,14.5), (27.5,7.5) | (482,324), (482,124), (523,224) |
| Title baseline | (0,17.5) | (133,81) |
| Recess label baseline | (0,16) | (133,103) |
