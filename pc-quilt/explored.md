# PCQuilt for Windows Demo: checklist

`[x]` = opened or tried in stage 1 (groups A and E: stage 2), with what was seen. `[ ]` = still open. "Seen" means only
that the menu or dialog was looked at. Say for each item what was done, what happened, the
screenshot, and whether it was tried, comes from the manual, or is still open. Manual:
`~/work/pc-quilt/manual/pcqdemo.txt`. There is no help file (see how-to.md).
Screenshots named here are in `~/work/pc-quilt/shots/`.

## Group A: drawing and editing a block

Toolbar tools
- [x] Pointer Tool (tried). Click a shape: black nodes on its corners (`f2`, `g21`). A click on a
      shape may first only deselect (seen after Enlarge Square): click again if no nodes show.
      Shift-click adds more shapes; theirs have magenta nodes (`g25`). Click empty block to
      deselect. Drag inside a shape: moves it, in grid steps (`g22`). Drag one node: moves only
      that corner (`g23`). Ctrl+Z puts a move back (`g42`). Delete key: deletes the selected
      shapes, both of a Shift selection (`g26`); Ctrl+Z brings both back (`g28`).
- [x] Grid Tool (tried). Click the button: dialog "Grid type? Please enter a number from 1 to 9:"
      with a box showing the current grid, OK, Cancel, Help (`a06`, `a14`). **The prompt is wrong:
      1 to 12 work** (`a05`/`a07` 12, `a09` 1, `a10` 10); 13 gives "Grid limit is 12" (`a02`), and
      the grid stays. 0 or letters: nothing happens, no message (`a08`, `a11`). Starts at 3.
      - With a block in Block #1 the button first asks "Block Exists": "Do you wish to move the
        current block to the Block Window?" Yes (default, so Enter), No, Cancel (`s_now`, `e2`).
        No (and Yes, not looked at in the Block Window): Block #1 is emptied **before** the grid
        dialog opens (`e3`); Cancel: block and grid kept (`e1`). The quilt picture keeps the old
        shapes until something redraws it (`a26`, `a27`).
      - **Cancel or Escape in the grid dialog does not keep the old grid: the grid becomes 3**
        (`a12`, `a13`-`a15` from 6; `sq4` from 1).
      - The button stays pressed; to open the dialog again, click another tool first, then Grid
        (`a04`: second click alone did nothing).
- [x] Line Tool (tried). Pointer is a cross. Each click puts a small square node; a dotted line
      follows the pointer. The shape closes and fills with the current colour when you click the
      first point again (`a22`) or click the **right button** (`a18`, three points). Right button
      with only two points: nothing, drawing goes on (`a21`). Escape throws the unfinished shape
      away (`a19`, `a20`). The quilt is redrawn as soon as the shape closes. It stays the current
      tool for the next shape.
      - Snapping (`gsnap`, `hz`, `wz`, `vz`): points jump to the grid. On grids 1-7 and 9, to line
        crossings and half-way points (so grid 1 = halves of the block, grid 3 = sixths; on
        grids 1, 2, 4-7 seen from one point each). On
        grids 8, 10, 11, 12 only to line crossings (seen; 10 from few points). It is not always
        the nearest one (grid 12, 7 px past a line in a 16 px cell went to the next line), so
        click close to the point wanted and check the node.
      - The first colour of a shape is the one in the current colour box (`a18`).
- [x] Drunkard's Path Tool (tried). One click places one unit, a grid square holding a quarter
      circle (radius about three quarters of the side) centred on the **bottom right** corner,
      which is the point clicked (`f1`: grid 3). Curve in the current colour, the rest of the
      square white. It is one object (`f2`: four nodes at the square's corners).
- [x] Triangle Tool (tried). Pointer is a small triangle. One click places one right triangle,
      right angle **bottom right**, filled with the current colour; the point clicked is where
      that bottom right corner goes, jumped to the grid (grid 3: half-square points) and kept
      inside the block (`tm`: eight clicks). The other three turns: Quick Tools.
- [x] Square Tool (tried). One click places a square with its **top left** corner at the point
      (`sq1`), jumped to the grid and kept inside the block. Point exactly at the wanted corner.
- Size of the triangle and square depends on the grid number (`sq3`, `szm` shots, `sz2`-`sz11`,
  `sq7`): grids 1-4: triangle one grid square, square half a grid square; grids 5-7: both one
  grid square; grids 8-12: triangle two grid squares wide, square one.
- [x] Paint Can Tool (tried). Pointer is a tipping can. Click a shape in Block #1: it takes the
      current colour (`h02`); Ctrl+Z puts it back (`h03`). **Shift-click** a shape: every shape of
      that colour in the block changes (`h04`). Empty block background: nothing (`h05`). In the
      quilt: one click paints that one piece only, the block unchanged (`h06`, `h07`); Shift-click
      recolours all pieces of that colour in the whole quilt (`h08`).
- [x] Eyedropper Tool (tried). Click a shape: its colour becomes the current colour and the tool
      turns into the paint can (`h10`). Click on empty background: nothing, stays eyedropper
      (`h11`).
- [x] Mirror Tool (tried). Acts at once. Shapes wholly in the **upper left quarter** of the block
      are reflected into the other three quarters (`h13`); shapes wholly in the other quarters are
      thrown away (`h15` -> `h16`); a shape crossing the middle line stays and is not copied
      (`h18`, `h20`; the crossing case seen with one triangle). Ctrl+Z undoes (`h14`).
- [x] Block name box "Block #1" (tried): an edit box; double-click selects a word, typing
      replaces it (`i02`: "Block TEST"). Clear All leaves the name (`i05`).
- [x] Drawing with a pattern (tried): click a fabric in the pattern bar (second bar); the current
      colour box shows it and triangle, square and line shapes are filled with it (`i05`).

Quick Tools window (right click with nothing selected; `r_quick`, `g44`)
- [x] Tried. Small window at the pointer. Row 1: pointer, line, paint can, mirror, square. Row 2:
      four triangles, eyedropper. Row 3: four drunkard's paths, "?" (help: the file-finding box
      "Where is the help file for PCQHELP?", `q8`). Picking a tool closes the window (`q2`); it
      also closes by double-clicking its control box (`q0`). The toolbar's Triangle and Drunkard
      buttons always give the first of each row again (`q6`).
      - Triangles (`trim`, all clicked at one point): 1 right angle bottom right, 2 bottom left,
        3 top left, 4 top right. **The point clicked is where the right angle goes** (all four).
      - Drunkard's paths (`drm`, `dr2b`-`dr3c`), named by where the curve's centre is: 1 bottom
        right (click = that corner), 2 bottom left (click = **middle of the left side**), 3 top
        right (click = **middle of the top side**), 4 top left (click = that corner). Numbers 2
        and 3 really do place that way (two positions each).
      - A piece that would leave the block is pushed back inside it.

Shape menu (right click on a selected shape; `r_obj`, `r_flip`, `r_mirror`, `f3`)
- With **two** shapes selected, Rotate Object and Flip > Horizontal Flip did nothing (`i10`,
  `i12`), and Copy (Ctrl+C) gave "You cannot copy the block to the clipboard in the demo version
  of PCQuilt" (`i13`); the same message with nothing selected (`i15`). Delete works on both.
- [x] Quick Tools: opens the Quick Tools window (`g44`)
- [x] Cut, Copy, Paste: greyed Paste until something is cut or copied; see Edit menu
- [x] Delete (`g43`)
- [x] Flip > Horizontal Flip (`f7`: left-right), Vertical Flip (`f9`: top-bottom). Tried on a
      drunkard's path unit; the shape is deselected afterwards.
- [x] Mirror Object > "Horizontal mirror", "Vertical Mirror" (tried, `f12`, `f16`, `f17`): adds a
      mirrored **copy** on the other side of the block's centre line (vertical line for
      Horizontal, horizontal line for Vertical); the original stays. Ctrl+Z takes it away (`f13`).
- [x] Rotate Object (tried): 90 degrees clockwise, in place; stays selected (`f4`, `f26`).
- [x] Enlarge Square (tried): the shape grows by half a grid square (grid 3) each time, top left
      corner fixed: a 32-pixel square went to 64 (`f18`), then 96 (`f23`); a one-square triangle
      to one and a half (`f27`). It is not only for squares. Ctrl+Z undoes (`f24`).

Edit menu (`m_edit`)
- [x] Undo  Ctrl+Z (tried): **one step only**, a second Ctrl+Z does nothing (`b06`, `g40`). Took
      back: a placed triangle (`b05`), Mirror Object (`f13`), Enlarge Square (`f24`), a move
      (`g42`), a Delete of two shapes (`g28`). After Cut then two pastes, one Undo went back to
      before the Cut, not just before the last paste (`g39`).
- [x] Copy  Ctrl+C (key tried): the pointer turns into a hand straight away (`g29`); each click
      in the block puts a copy there (top left of its box at the point; it may hang over the edge
      and is clipped, `g31`), with a dashed outline. It stays a hand for more copies until
      another tool is chosen.
- [x] Cut  Ctrl+X (key tried): the shape goes (`g33`); no hand yet, a click does nothing.
- [x] Paste  Ctrl+V (key tried after Cut): hand; click to place, again and again (`g36`-`g38`).
      Edit menu shows Undo, Cut, Copy, Paste, Clear All with those keys (`g30`).
- [x] Clear All  Ctrl+A (key tried; **No is the default button**, `w_ca`): "Clear Screen Alert": "This will clear all objects from the
      screen. Are you sure you want to continue?" Yes, No (`a28`). Yes: Block #1 and the quilt are
      both empty, and the "Border Cycle F5" box goes blank (`a29`).

### Other things seen in groups A and E
- Keys: F6, F9, Ctrl+W, Ctrl+D, grey + and - work as listed. F keys must be sent as keycodes
  here (how-to.md); stage 1's F1 "nothing visible" was sent wrongly; F keys retried (group F).
- "Grid limit is 12", or 0 after "Block Exists" > No: Block #1 shows no grid lines until
  something is drawn, then a grid of 3 (`t29`, `t30`, `t33`).
- Seen once, not reproduced (and not retried since): a box "Division by zero" after a few "Grid limit is 12" messages
  and another grid entry; its OK **ended the program** (`p0`, `p3`).
- Typing into the grid box: the old number is selected, so just type. Double-click does not
  select it: digits are added to it (`t27`).

## Group B: blocks, opening, the Block Window

How to make a quilt from ready-made blocks (tried, `b01`-`b11`): Ctrl+O; in the list click a
block, Ctrl+click (or Shift+click) more; OK: they appear in the Block Window. Click a block: it
goes into Block #1 (empty) and the quilt is drawn. Hand Tool; click a second block; click the
Block #2 square. Press the magenta-and-green quilt button. F2/F3/F4 for the size.

Blocks menu (`b104`): "Flip Block" (submenu "Horizontal Flip", "Vertical Flip"), "Rotate
Block", "Rotate Corner", "View Block on Point" (greyed), "Move Block to Block Window", "Get
Block from Block Window", "Grab Quilt Block", "Clear Block #1", "Clear Block #2", "Toggle Grid
Lines F8".
- [x] Flip Block > Horizontal Flip (left-right, `b111`), Vertical Flip (top-bottom, `b112`).
- [x] Rotate Block (tried, `b113`): the whole block 90 degrees clockwise.
- [x] Flip and Rotate, side effect (tried, `b111`, `b119`, `b121`): **if Block #2 is empty, a
      copy of the block as it was before goes into Block #2**; if Block #2 has a block it is
      left alone.
- [x] Rotate Corner (tried, `b114`, `b117`): what is in the upper left quarter is copied into
      the other three quarters, each turned (90, 180, 270 degrees); everything outside that
      quarter is thrown away.
- [ ] View Block on Point: greyed in every state seen.
- [x] Move Block to Block Window (tried, `b122`, `b123`): added at the end of the Block Window
      under the name in the name box; Block #1 is left empty; the quilt is not redrawn.
- [x] Get Block from Block Window (tried, `b108`): opens the Block Window, like the Hand Tool.
- [x] Grab Quilt Block (tried, `b127`-`b129`): pointer becomes a hand; click a block in the
      quilt, then click Block #1: that block is put there, with its grid.
- [x] Clear Block #1 (tried, `b105`): at once, no question; grid lines stay, name stays; Ctrl+Z
      brings it back (`b106`). Clear Block #2 (tried, `b107`).
- [x] Toggle Grid Lines F8 (key tried, `b130`-`b132`): grid of Block #1 off and on.

File
- [x] New..  With a block in Block #1: "Block Exists": "Do you wish to move the current block to
      the Block Window?" Yes, No, Cancel (`b134`). Yes (tried): the block is added to the Block
      Window, then the grid dialog (showing the current grid), then an empty grid (`b135`,
      `b136`). The quilt and the name box are not changed.
- [x] Open..  Ctrl+O, dialog "Open" (`f_open`, `f_types`, `f_grids`, `b96`, `b144`): name box,
      file list, Directories, Preview with "3 patch" etc., "List Files of Type": Blocks (*.pc*),
      Quilts (*.qlt), Borders (*.bdr); second list "all, 2 ... 8 ..." (only that grid: 4 lists
      *.pc4, `b145`); Drives; OK, Cancel, Help. Arrow keys move down the list and preview each
      (`b146`); Enter opens.
- [x] Open blocks (tried): Ctrl+click adds one, Shift+click takes the range from the last one
      clicked (`b02`); they are **added** to what is in the Block Window (`b147`).
- Trap seen twice (stage 1): typing `twister.qlt` while the type is still Blocks, then Enter,
  shows an empty Block Window. Choose the type first. The type box remembers the last choice;
  seen once saying "Quilts" while the Block Window's Open listed blocks (`b143`).

Window > Block Window, and the Hand Tool
- [x] Block Window (`b03`): pictures with names, six to a row, **24 at most**. The pointer is a
      hand.
- [x] Its File menu (`w_bfile`): Open...  Ctrl+O, Open Library, Save Block Window (greyed),
      Print Block Window (greyed), Exit Window (tried, back to the design window, `b159`).
- [x] Open Library (tried): "Library Files (*.lbr)", `34mix.lbr`, "no preview"; its 22 blocks
      are added (`b158`). If they would pass 24: "Library is full", and the window holds 24
      (`b55`).
- [x] Names under the pictures can be edited: double-click, type (tried, `b57`).
- [x] Edit > Delete a Block (tried): then click the block: "Confirm Delete Block": "Are you sure
      you wish to delete the current block?" Yes, No (`b51`). The rest close up (`b52`).
- [x] Edit > Clear Block Window (tried): "Clearing Block Window": "This will erase all blocks in
      this window. Are you sure you want to continue?" Yes, No (No is the default) (`b58`).
- [x] Window > Design Window (tried).
- [x] Hand Tool (tried): opens the Block Window; click a block: back to the design window, the
      pointer a hand holding it (if Block #1 was empty it has gone straight in, `b04`). Then
      click where it goes:
      - Block #1: if one is there, "Block Exists": "Do you wish to move the current block to the
        Block Window?" Yes, No, Cancel, and a box **"Do not show this message next time"**
        (`b45`, `b139`). Yes adds the old one to the window (`b47`). With the box ticked and No,
        later replacements throw the old block away without asking (`b141`, `b142`).
      - Block #2 (`b08`); the quilt (a single block in that square: sampler, see Group C);
      - the band round the quilt: a block sits there as a border block (`b148`, `b149`). After a
        quilt button redraw, a block put in a corner showed in all four corners and one put at
        the side was gone (`b157`; seen once).
- [x] Block #2 (tried): drawing tools do nothing on it (`b150`); Paint Can works (`b153`);
      Pointer selects a shape, but Delete did nothing (`b155`). Painting in Block #2 once redrew
      the quilt with another block (from the library loaded earlier) instead of Block #2; a
      quilt button put it right (`b153`, `b156`, `b157`; seen once). Write stage: not
      reproduced with the library loaded (`w_p3`-`w_p5`); once a paint did not redraw the
      quilt until a quilt button was pressed (`w_p2`).
- [x] Opening a quilt replaces the quilt picture (`q4t`). A block already in Block #1 is left
      alone; **with Block #1 empty, one of the quilt's blocks is put into it** (write stage,
      `w_q1`, `w_q4`; also stage G `i08`). All five samples open (`q4t`, `qcac`, `qtri`, `qtwi`,
      `q1t`). After that, F3 and the quilt buttons keep the quilt's border and fill it with
      **Block #1 and #2**, not the opened quilt's blocks (write stage, 4test, `v_o1`-`v_o3`).

## Group C: quilts

The quilt area is at the right. All points as in how-to.md; shots are `b09`...`b95`.

Toolbar
- [x] Quilt of Block #1 (magenta) (tried, `b11`): block #1 repeated.
- [x] Quilt of Blocks #1 and #2 (magenta and green) (tried, `b09`): checkerboard, block #1 in the
      top left. (Manual: with no block #2, blank squares alternate.)
- [x] Quilt of Block #2 (green) (tried, `b10`): block #2 repeated.

Quilts menu (`b15`): "4 X 6 F3", "6 X 4 F4", "5 X 5 F2", "Customize...", "Draw Medallion Quilt",
"Mirror Quilt Blocks Ctrl+F", "Clear Quilt", "Toggle Quilt Grid".
- [x] 4 X 6 F3, 6 X 4 F4, 5 X 5 F2 (keys tried, `b12`-`b14`): across x down. Stripping and its
      colours are kept (`b38`).
- [x] Customize... (tried): "Quilt Layout" (`b16`): "Number of blocks across" 5, "Number of
      blocks down" 5, "Size of block" 12 with "inches" / "centimeters", "Size of stripping in
      between" 0, "Size of border" 12, "Size of Quilt" 84 X 84, a line picture that follows what
      is typed, OK, Cancel, Help.
      - Size of Quilt = across x block + (across - 1) x stripping + 2 x border, and the same
        down (tried: 6 by 4, block 10, stripping 2, border 12 = "94 X 70"; `b31`).
      - More than 42 blocks (across x down): "Block limit is 42. Please adjust entries"
        (7 x 6 accepted `b35`, 7 x 7 refused `b36`).
      - **The border size is not kept**: typed 6 or 4, OK, reopened: 12 again (tried twice,
        `b31`, `b33`). The number stayed in "Size of Quilt" only while the box was open.
      - Choosing centimeters leaves all the numbers as they are (`b34`).
      - **Trap:** the boxes show only about two digits and typing is *inserted*, so a box can
        hold "1012" and show "10". Double-click the number (selects it), then type, and check
        "Size of Quilt".
      - Stripping (lattice) > 0 draws strips between blocks, with small squares where they cross
        (`b30`). F2/F3/F4 keep it.
- [x] Painting the lattice and the border (tried): Paint Can on any strip colours **all** strips
      (`b39`); on a crossing square, all the crossing squares (`b40`); on the band round the
      quilt, the whole band (`b41`).
- [x] Mirror Quilt Blocks Ctrl+F (tried, `b62`): the upper left quarter of the whole quilt is
      reflected into the other three (the middle row and column of a 5 x 5 are half reflected).
      The painted band round the quilt went white. Ctrl+F again does not undo (`b63`); a quilt
      tool button draws the plain quilt again, band colour back (`b64`).
- [x] Clear Quilt (tried, `b65`): at once, no question: blocks and strips gone; the band keeps its
      colour; the block in Block #1 stays. F2 or a quilt button brings the repeat quilt back
      (`b68`).
- [x] Toggle Quilt Grid (tried): on a repeat or sampler quilt nothing to be seen (`b42`, `b43`,
      `b66`, `b74`, `b75`). On a medallion quilt it takes the grid away and draws it again
      (`b80`, `b81`; here the old lattice was drawn over it too).
- [x] Sampler: blocks placed one at a time (tried, `b71`-`b73`). Quilts > Clear Quilt; Hand Tool;
      click a block in the Block Window; click a square of the quilt. The hand keeps the block,
      so further clicks place it again; Hand Tool again for another block. With stripping set,
      the strips are drawn at the first placing, and the whole fifth column of a 5 x 5 showed in
      the strip colour until a block was put there (`b72`, `b73`; seen with one layout only).
- [x] Shapes drawn on the quilt (tried): Square Tool on an empty square of a sampler put a small
      square there (`b76`). (Manual: Drunkard's Path, Triangle and Square work in "block,
      border or quilt".)
- [x] Painting on the quilt: see Group A, Paint Can.
- [x] In medallion mode the menu item reads **Erase Medallion Quilt**: "Do you wish to draw
      another medallion quilt? Press cancel to save current quilt." Yes, No, Cancel; No gives an
      ordinary quilt of block 1 (write stage, `v_m2`-`v_m5`).
- [x] Draw Medallion Quilt (tried): "Erasing Quilt": "Do you wish to erase the current quilt?
      Press cancel to save it to disk first." Yes, No, Cancel (`b77`). Yes, then the grid dialog
      (grid number as for a block; 4 tried, `b78`), then the quilt area becomes a fine grid with
      a horizontal and a vertical centre line (`b83`).
      - Triangle and Square place small shapes as in a block (triangle's right angle at the
        point clicked, `b84`, `b85`); Drunkard's Path too (`b89`; on the first one an outline of
        the arc stuck out of the square until the next redraw, seen once).
      - Pointer selects a shape (nodes); Delete removes it; Ctrl+Z brings it back (`b91`-`b93`).
      - **Ctrl+F (Mirror Quilt Blocks) is the way to build the medallion**: what is drawn in the
        upper left quarter appears in all four quarters (`b88`, `b90`).
      - The toolbar Mirror Tool acts on Block #1, not on the medallion (`b86`).
      - A quilt button then asks "Erasing Quilt": "Do you wish to erase your medallion quilt?
        Press <No> to save it to disk first." Yes, No (`b94`). Yes: repeat quilt (`b95`).

Opening quilts
- [x] Open > Quilts lists 1test, 4test, cactusfl, trisqr, twister. Double-clicking 1test.qlt
      opened a finished quilt with a sawtooth border (`o6`). All five tried (see Group B, end). Quilt Layout
      after opening 1test showed 5 by 5 with the block size last typed (`b99`).

## Group D: borders

Tried in stage D+F (screenshots `D00`...`D96`, `Dcyc.png`). "Band" = the margin round the quilt where
the border goes. Points are guest pixels with the 5 x 5 layout: band 275..611 x 134..470, quilt
323..563 x 182..422, so the band is 48 wide.

Drawing your own border (all tried)
- [x] Border Tool (toolbar 248,54): with no ready-made border showing, "Grid type? Please enter a
      number from 1 to 9:" (`D01`), as for a block, but 7 gives "Border grid limit is 6" and no grid
      (`D44`); 3 is offered. OK shows the **border grid** over the top left of the band: a square of
      two band widths (`D02` grid 3: 6 x 6 cells; `D47` grid 6: 12 x 12). **Escape in the dialog
      still shows the grid (3)** (`D96`; stage 1 saw the same with Cancel). (Manual: "a number from
      2 to 12" is for the Grid Tool.)
- [x] What the grid means (`D49`, `D64`, `D68`): the grid has three usable squares. The **corner
      square** (top left of the band) appears in all four corners; the square **right of it** is the
      unit repeated along the top (5 times for 5 blocks across), shown mirrored top-bottom along the
      bottom; the square **below the corner** is the unit repeated down the left side, mirrored
      left-right down the right. (The fourth quarter of the grid lies on the quilt itself.) The
      units along a side are copies moved along, not mirrored.
- [x] Triangle, Square, Line tools draw in the border grid as in a block (`D04`, `D48`, `D58`).
      Sizes follow the border grid (grid 3: 16 px triangle; grid 6: 8 px).
- [x] Press Border Tool **again**: the drawing is expanded all round the quilt; the corner grid stays
      (`D07`, `D49`). Draw more and press it again to redraw.
- [x] Editing: Pointer selects a border piece (nodes); right click inside it: the shape menu (Quick
      Tools, Cut, Copy, Paste greyed, Delete, Flip, Mirror Object greyed, Rotate Object, Enlarge
      Square; `D60`); its Delete worked (`D62`). Ctrl+Z works (`D57`). A click near a node of a small
      piece moves that node instead (`D54`/`D55`: all copies changed on the next expand). The Delete
      key on that node-moved selection did nothing (`D54`; seen once).

Painting a border (tried)
- [x] Paint Can on the empty band colours the whole band (`D32`). On a border piece: that piece
      (`D33`); Shift-click: all pieces of that colour (`D34`). **The next quilt redraw repeats the
      painted unit**: one cyan tooth came back on every third tooth of top and bottom (`D35`).
      A quilt button keeps the border and its colours (`D35`).

Borders menu (`D08`, `D10`)
- [x] Expand Border Grid: grid lines over the whole band (`D09`); the item then reads "Reduce Border
      Grid", which goes back to the corner grid (`D13`). This is not the same as pressing the Border
      Tool again.
- [x] Flip Border > Top / Side: draws the top unit flipped onto the bottom edge / the left unit
      flipped onto the right edge (`D66`, `D67`), which is what expanding does anyway. On a border
      already expanded, or a ready-made one, nothing visible changes (`D12`, `D15`, `D21`, `D22`,
      `D50`, `D51`).
- [x] Mirror Border  Ctrl+B: the second half of each side is replaced by the mirror image of the
      first half, so the pattern turns round at the middle. On Wild Goose Chase one press did all
      four sides (`D23`, a gap shows at each middle; a second press: no change). On a drawn border
      (two borders tried) the first press did left and right only, the second the top, and the
      bottom never changed (`D16`-`D18`, `D69`-`D71`, `D73`, `D74`). Write stage: on a border of
      one triangle in the top unit and one in the left, **one press did all four sides**, two
      more changed nothing (`w_b1`-`w_b4`). **A quilt button redraw loses
      the mirroring** (`D72`).
- [ ] Erase Border Line: **effect not found**. No visible change with a ready-made border or a drawn
      one, selected piece or not (`D38`, `D75`, `D77`); it leaves the Line Tool selected (`D77`), and
      two clicks then only start an ordinary line (`D79`, `D80`).
- [x] Clear Borders: at once, no question: border, grid and band colour gone, name box back to
      "Border Cycle   F5" (`D19`, `D42`).
- [x] Toggle Border Grid  F7: corner grid off and on (`D36`, `D37`).
- [x] Wild Goose Chase Border (`D20`, name box "flyingg"), Sawtooth Border (`D25`, "Sawtooth"),
      Crows Foot Border (`D26`, "crowfeet"), Sample Border #1 (`D27`, "sample1"), Sample Border #2
      (`D28`, "sample2"): each replaces the border at once, no question; pieces unfilled, ready to
      paint. No border grid is shown with them. The same three came up with a 4-grid block
      (`D88`-`D90`, `D93`; the files `saw4`, `crow4`, `flyg4` were not picked).
- [ ] Change Sample Border: greyed in every state seen (no border, drawn, sample shown; `D29`,
      `D82`). The EXE has a "Replacing Sample Border" box asking which one to replace (not seen;
      presumably the full version).
- [x] Cycle Through Borders  F5: one press per border, all `*.bdr` files in alphabetical order, name
      in the box by Help: DIAMOND, FLYG4, FLYINGG, SAMPLE1, SAMPLE2, SAW4, SAWTOOTH, CROW4,
      CROWFEET, then round again (`Dc01`-`Dc12`, `Dcyc.png`; started after sample2).
- [x] Open > List Files of Type "Borders (*.bdr)": the nine files above; preview shows the corner of
      the border (`D85`, `D86`); OK puts it round the quilt, name "diamond" (`D87`).
- [x] Borders follow the quilt size: sawtooth stayed right after F3 (4 x 6, `D94`).
- [x] Border Tool with a ready-made border showing: no dialog, no visible change (`D41`; seen once).
      Clear Borders first to draw your own.
- A block from the Block Window can also be put in the band (Group B).

## Group E: colours, palettes, fabrics

- [x] Colour bar (tried). Click a swatch: it becomes the current colour, shown in the box by the
      block name; many are dithered mixes on a 16-colour screen. The arrows scroll the bar one
      swatch per click; past the colours come empty white places, and the right arrow stops there
      (`j01`-`j06`, `j05` = end). Each palette file has 64 places (4 rows of 16).
- [x] Palette list (arrow right of the name): PALETTE, BLUES, FALL, GRAYRED, PALETTE, PASTEL
      (`k01`; the top entry repeats the default). Choosing one (all five tried, `k03`-`k07`)
      recolours **everything already drawn**: a shape keeps its place in the bar and takes that
      palette's colour, as does the current colour and in FALL and GRAYRED the quilt's border
      area. Choosing again reads the file again, so unsaved colour edits are lost (`p14x`).

Color menu (`m_color`, `k08`)
- [x] Edit Color Palette: "Color Palette" (`c_editpal`, `p01x`): Red, Green, Blue sliders with
      number boxes, a sample square, "Click on Color Bar to edit color", a grid of 4 x 16 places,
      Add Color, Replace Color, Help, Save Edit, Cancel Edit. Click a swatch: its numbers load
      (`p03x`). Change the numbers (typed numbers drift by a few as they are typed: 255 came out
      as 250, 200 as 201; look before going on). Replace Color puts the mix on the chosen swatch
      (`p06x`); Add Color puts it in the first empty place (`p07x`). Save Edit: the colour bar
      changes, and shapes using an edited colour change with it (`p11x`-`p13x`). Cancel Edit:
      no change (`p16x`). Edits live only until the palette is chosen again or the program ends;
      no file is written (PAL dates unchanged). Seen once: after Default Palette had replaced
      GRAYRED, the editor still showed GRAYRED's swatches (`p01x`).
- [x] Default Palette (tried): back to PALETTE, drawing recoloured (`o04x`).
- [x] Change Palette  F6 (tried, menu and key): next palette. Order seen: BLUES, FALL, GRAYRED,
      PALETTE, (PALETTE again), BLUES...; **PASTEL never came up** (`m00`-`m09`, nine presses).
      The first press from the start showed BLUES colours with the name still "PALETTE" (`m01`).
- [x] Save Custom Palette: greyed, also after Save Edit (`p09x`).
- [x] Change Block Background  +/- (tried: grey keypad + and -, and the menu item `p20x`): the
      background of Block #1, Block #2 and the quilt's inside steps through the palette, + to the
      right, - back (`n00`-`n03`).
- [x] Change Quilt Background  F9 (tried, key and menu): only the quilt's background steps
      through the palette, separately from the block's (`n04`, `n05`, `p17x`).
- [x] White Background  Ctrl+W (tried): block, Block #2 and quilt backgrounds white (`n06`).
- [x] Default Background  Ctrl+D (tried): back to pale grey (`n07`).

Pattern fills (flower button; `t_pattern`, `t_patfile`, `s01x`)
- [x] "Pattern Fills" (tried): the pattern bar (18 patterns and a blank end), the line "Choose a
      paint color-click on grid to color", an 8 x 8 grid, two small squares (top: how the grid
      looks as a pattern; bottom: paint colour), the colour bar, Edit Pattern, Replace Pattern,
      Clear Grid, Restore Pattern, Close, Help, menu File (Open.., Save greyed).
- [x] Edit a pattern (tried): press Edit Pattern ("Click on a pattern to edit"), click one in the
      bar; it fills the grid (`s04x`). Click a colour in the lower bar, click squares to paint
      (`s06x`). **Right-click a square: all squares of that colour change** to the paint colour
      (`s07x` teal, `s11x` white, `t11`). When the clicked colour is a dithered mix (16-colour
      screen) only every other square changes (`t12`, `s14x`). Clear Grid: all white (`s10x`).
      Restore Pattern: back to the pattern as taken (`s09x`).
- [x] Replace Pattern (tried): press it ("Click on a pattern to replace"), click a place in the
      bar: the grid goes there (`t15`), in both bars. Shapes already drawn with that place show
      the new pattern when next redrawn (`t17`-`t19`). No file is written; after a restart the
      original patterns are back (`t34`).
- [x] File > Open.. (tried): "Open", list of `*.fbq` (birds, bluebell, bluepat, bluestr, brocade,
      brown, garden, plaid, purp2, purpflwr ...), Preview, "Picture Files (*.fbq)" (`t21`). OK
      loads it into the grid with "Click on a pattern to replace" (`t23`; plaid). Save greyed.
- [x] Help buttons here and in the Color Palette box (stage D+F): the file box "Where is the help
      file for PCQHELP?"; Cancel gives "RoboHELP - Help Button VBX": "Unable to find the specified
      help file. Make sure the file is located in the same directory as the application." (`F20`,
      `F21`, `F23`, `F24`).
- [x] Color Palette sliders (stage D+F): arrow button +1 (`F16`); click in the slider track: a step
      of 10 (`F19`; `F17` showed 20 after two clicks); drag the thumb to any value (`F18`).
      Colour sample and number follow. Left with Cancel Edit.

## Group F: the rest

File menu (`m_file`, `m_printquilt`)
- [x] Save Block  Ctrl+S, Save Quilt, Save Border: greyed, also after drawing
- [x] Print Setup..., Print Block, Print Template...: greyed
- [x] Print Quilt > Draft Mode: full screen "Print Quilt" preview with Close and the message
      "This is a preview of the printed quilt. The demo version of PCQuilt will not print the
      quilt" (`pr1`). Fine Line Mode: greyed
- [x] Printer Tool button (tried): the same preview and message (`F01`).
- [x] Preferences.. (`f_prefs`, `f_seam`): Fabric Estimation: estimate in yards / meters;
      Printing: Print Block in Color (off), Print Quilt in Color (on); Seam Allowance: list 1/8,
      1/4, 3/8, 1/2 with "inch", or a number (7) with "mm"; OK, Cancel, Help. **Not kept**: meters
      chosen, program restarted, back to yards, 1/4 inch (`F36`).
- [x] Exit: File > Exit closed at once, no question and no order form (a drawn block and a sample
      quilt open); the control box on a freshly started program: same. With a session full of new blocks and quilts,
      File > Exit also closed at once, no question (`b161`; tried, and again `F27`). Not seen: the
      EXE's "Some blocks may not be saved. Are you sure you want to quit?", or the order form the
      splash and README promise. A Windows Help window opened from the program stays open (`F27`).

Other buttons
- [x] Estimate Yardage (tried): full screen "Estimated Yardage": a row per colour (swatch), column
      "Yard(s)", picture, "Quilt Name" (an edit box, not tried), "12 inch block", size "84 X 84",
      Print (greyed), Done, Help; message "The demo version of PCQuilt for Windows does not show
      yardage estimations." (`t_yard`, `F08`). In **yards** no figures appear (`F10`). With
      **"estimate in meters" the demo does show figures**, column "Meter(s)", after the same
      message: 5 x 5 (84 X 84): 1m 20cm, 35cm, 1m 20cm, 1m 35cm, 35cm (`F14`); 6 x 4 (96 X 72):
      1m 15cm, 35cm, 1m 20cm, 1m 35cm, 35cm (`F09`), for block arrowhea.pc4. Seen twice; whether
      they are right is not checked. Help there: the file box, then "Unable to find the specified
      help file" (`F11`, `F13`).
- [x] Selection Tool: "The copy tool is not available in the demo version of PCQuilt'"
      (`t_sel`). While it stays pressed, a click in the block brings the message again

Help and start
- [x] Splash "PCQW Demo", "updated July 1997", "Start Program" (`p2`, `F35`): 30 day trial text,
      "$85 plus $4 shipping", 1-800-731-8886, "PCQuilt copyright 1987-1997", web address line (not
      clicked).
- [x] Help menu (`F38`): Contents.., Search for Help On.. (greyed), About..
- [x] Help > Contents..: "Cannot open Help file."
- [x] F1 (keycode; tried): Windows Help starts with "Cannot open Help file." (`F02`). Stage 1's
      "nothing visible" was wrong.
- [x] Toolbar Help button (tried): "Where is the help file for PCQHELP?" (`F05`), then "Unable to
      find the specified help file".
- [x] Help > About..: "About PCQuilt For Windows", version 1.0, Nina Antze, 7061 Lynch Road,
      (707) 823-8494, Copyright 1987-1996
- [x] Window menu in the design window: only "Block Window" (`F37`).
- [x] Short cut keys from the manual, all tried (F keys as keycodes): F1 Help (`F02`), F2 5 x 5,
      F3 4 x 6, F4 6 x 4 (`D94`, `D96`, Group C), F5 next border (Group D), F6 next palette
      (Group E), F7 border grid (`D36`), F8 block grid (`b130`), F9 quilt background (Group E),
      grey + and - (Group E). Right mouse button: closes a line shape, Quick Tools, shape menu
      (Group A; shape menu in a border too, `D60`).
- [x] Program group "PCQuilt Demo" (`F32`): pcqwdemo, Pcqdemo (the Word manual; without Word: "No
      application is associated with the specified file..." `F33`), ReadMe (opens README.TXT in
      Notepad, `F34`: manual about 15 pages, "Any files changed will be backed up and you can
      un-install this program at any time", order form in the manual and on exit), Uninstall (not
      run).

Still open
- [ ] Uninstall; "Quilt Name" box; the splash's web address line.

## Group G: file formats (no saving, so from the maker's samples)

Done in stage G. Layouts and what is confirmed: `format.md`; reader: `tools/pcquilt.py`. Altered copies of samples are kept in `~/work/pc-quilt/fmt/altered/` (moved out of the program's folder again).

- [x] `*.PC3`, `*.PC4` blocks (tried: `g03`, `g06`, `h01`, `i05`)
- [x] `*.QLT` quilts (tried: `g08`, `h03`, `i08`), `*.BDR` borders (tried: `i09`), `34MIX.LBR` library (tried: `j02`)
- [x] `*.PAL` palettes (tried: a new file shows in the palette list and works, `j05`, `j06`), `*.FBQ` patterns (tried, `j08`)
- [ ] `*.pct`, `*.pcd`: named in the EXE, no such files installed
- [x] A small reader
- Seen while testing, for the guide: a bad file can **close the program** ("Illegal function call" `g11`/`g12`, "Subscript out of range" `i03`). A new `.PAL` or block file copied into the program's folder is listed like the others.
- Seen once: opening a quilt (with a border) on a freshly started program, Block #1 empty, also put a block of the quilt into Block #1 (`i08`). Stage B+C says Block #1 is not touched; retry with Block #1 empty and filled.

## Help file topics (from `pcqhelp.GID`; the help itself is not there)

Block Collection, Block Menu, Block Window, Blocks, Border Tool, Borders, Clear Block,
Clipboard, Color, Color Background, Color Blocks, Color Palettes, Contents, Copy to Clipboard,
Custom Borders, Delete Blocks, Design Window, Drawing Blocks, Drunkards Path Tool, Enlarge
Square, Estimate Yardage, Estimate Yardage Tool, Estimating Yardage, Exporting Files,
Eyedropper Tool, Fabric Patterns, Grid Tool, Grids, Hand Tool, Lattice Stripping, Library of
Blocks, Line Tool, Medallion Quilts, Menu Short Cuts, Mirror Tool, Moving Shapes, Paint Can
Tool, Pattern Editing, Pattern Tool, Pointer Tool, Preferences, Printer Tool, Printing,
Printing Blocks, Printing Quilts, Printing Templates, Printing the Block Window, Printing
Yardage Estimations, Quick Tools, Quilt Menu, Quilt Size, Quilt Tools, Repeating Shapes,
Reshaping, Right Mouse Button, Rotate and Flip Blocks, Sample Quilts, Sashing, Saving Blocks,
Saving Borders, Saving Fabric Patterns, Saving Palettes, Saving Quilts, Saving Your Work,
Select Shapes, Selection Tool, Shape Editing Menu, Short Cut Keys, Square Tool, Templates,
Tools, Triangle Tool.
