# BeckerCAD ST advanced drawing and layer checks

Tested in Abacus US-1.29 on a blank default A4 page in ST High. Coordinates listed as pixels refer to the 640 × 400 captures. The page at startup extends from (108, 42) to (530, 336). The source for the icon names and unverified details is the Abacus manual, printed pp. 4-33–4-52 for icon bar 2 and pp. 4-60–4-65 for Layers (PDF pp. 159–178 and 186–191).

## Layers

- **Add** installed layer 2 and made it current. The notice reads “Layer no.2 now installed and active.” There was no name field. After returning, the title bar said Layer 2. I drew a horizontal line from (163, 90) to (359, 90) on that layer. Add notice.
- **On** showed “Which layer do you want activated (1-2)?” Entering 1 made it current while keeping the layer-2 line visible. I drew a vertical line from (260, 66) to (260, 235) on layer 1. On prompt.
- **Overview** (Ctrl+) opened the numbered grid. Layer 1 had a dot pattern for the current layer, layer 2 was reverse video, and uninstalled numbers were grey. Click the close box at the upper left to dismiss it. [Overview.
- **Deactivate** prompted for a layer number. Entering 2 hid the horizontal line while layer 1 remained current. Entering 1 instead produced “Can't deactivate the currently active layer!” Layer 2 deactivated, current-layer alert.
- **Activate** after Deactivate 2 brought the horizontal line back while the title continued to show Layer 1. Use **On** when the layer also needs to become current. Activated.
- **All off** hid the horizontal line on layer 2. The vertical line on current layer 1 stayed visible. I saved the visible pair from the same drawing as LAYERON.CAD before All off and LAYEROFF.CAD afterward. All off.
- **All on** restored the horizontal on layer 2 while layer 1 remained current. All on.
- **Remove** asked “Which layer do you want deleted (1-2)?” I entered 2 on a disposable loaded copy and answered Yes to “Are you sure?” The layer-2 line disappeared. **On** could then make the empty layer 2 current. Number prompt, confirmation, removed line, empty layer 2 current.

## Crosshatch

I drew a rectangle with icon bar 1 from (225, 122) to (400, 223) and saved BOXPLAIN.CAD. I clicked the dashed range frame at far right on the upper toolbar row, chose **Active** in “Which objects do you want to use the editing functions on?”, and clicked at (205, 105) and (418, 240). The title strip reported “The range contains 4 objects!” I selected toolbar **2** and clicked its bottom-right diagonal-stripe icon. The default pattern filled the rectangle with vertical lines. I saved BOXHATCH.CAD from the same drawing. Range choices, range count, result before save.

### Saved layer and hatch evidence

The screenshots in [testdata/advanced](../testdata/advanced/README.md) show these four files reopened after a Hatari restart. LAYERON and LAYEROFF have identical bytes and both reopened with both lines visible. The display state with layer 2 hidden is in the pre-save capture. The hatch added 24 five-millimetre-spaced native line segments of type 18, carrying group ID 2. The four rectangle segments remained type 1000 with their original geometry and changed column 11 from 0 to 1. See [format notes](format.md) for the structure of the records.

## Advanced line tools

Select **2** beside the icon strip. The top-row centres are x = 139, 175, 211, 247, 283, 319, 355, 391, 427 and 462 at y ≈ 355. Lower-row tools use the same columns at y ≈ 386. Move the pointer outside the sheet when changing tools. In the emulator tests, moving from the sheet out through the right margin before moving across the toolbar made a change of tool reliable. The active icon inverts.

- **Plumb Line**, column 1. Clicked the horizontal original at (196, 105), then (240, 72). The new perpendicular runs vertically from the second point to the original. The manual says it can extend to the imaginary extension of the original line.
- **Trim First Line**, column 2. Clicked the left part of the horizontal at (378, 105), then the vertical at (410, 91). The left part remained, the right part was removed and the entire vertical retained. Click the section to keep.
- **Trim Both Lines**, column 3. On an existing T after the horizontal was already trimmed, clicked the horizontal at (160, 192) and the upper part of the vertical at (205, 169). The lower part of the vertical was removed. The manual says this tool extends disjoint lines to their intersection.
- **Rounding Corners**, column 5. Clicked the left part of an intersecting horizontal at (169, 284) and the upper part of the vertical at (205, 264). Both unselected ends were removed, leaving two legs joined by an arc. On two lines which stopped short of intersecting, it also joined them into a rounded corner. The radius setting is in **Parameters → Utilities** per the manual.

The source geometry, plumb, trim and round results, and trimmed pair after both lines were used show these changes. The two rounded corners show two applications of **Rounding Corners**.

- **Break Line**, column 4. Clicked the horizontal at (373, 192) on the (335, 192)–(495, 192) line. The mark looked unchanged. I then selected the left half with the Arrow tool at (364, 192). The handles revealed endpoints around x = 335 and x = 414 and a new middle handle around x = 374. Its displayed length was 56.2 mm. That click selected the line. The program placed the break at the original line's midpoint. Arrow selection.

- **Create Chamfer**, column 6. In a disposable open of EDGES.CAD, selected the upper-left horizontal near its right end at (280, 105) and the upper-right vertical near the top at (410, 73). A diagonal joined the nearest endpoints at (290, 105) and (410, 68). Both source segments were visible afterward. Chamfer result.
- **Pull Lines**, column 7. On the horizontal from (160, 145) to (425, 145), selected near (305, 145), then moved to (310, 100). The original endpoints stayed in place and the two parts followed the cursor to the new joint. Clicked the intended joint to fix the two legs. A further click on the result began another edit. Moving preview, final pair.

- **Pull Corners**, column 8. Clicked the EDGES corner at (205, 192), moved to (225, 207) and clicked once. The two incident lines followed the moved corner while the outer endpoints remained in place. Pulled corner.
- **Change Line Length**, column 9. Selected the horizontal at (270, 105), moved the pointer and clicked. The endpoint nearest the selection moved along the original horizontal from near x = 290 to x = 173. Judge the new length from the live outline. Shortened line.
- **Angle**, column 10. Selected a horizontal line near its right end. The numeric prompt reads “Please enter angle in degrees! (0-360)”. Entered 45 and clicked after moving the mouse. The added line joined the right endpoint and ran up and to the right at 45°. The cursor reached the page edge before committing the length in this test. Prompt, result in lower right.

## Circles and other conics

On a blank page I put ordinary circles at (179, 110), (284, 110), (417, 112) and (184, 252), with radii of 22, 19, 28 and 28 screen pixels respectively. I left a pause after each shape or edit to let BeckerCAD finish its redraw. The original circles precede these tests.

- **Tangents between Two Circles**, lower column 5. Selected the first two circles at (200, 110) and (265, 110). The program drew upper and lower external tangents, resulting in a belt-shaped outline. CONICS.CAD stores each circle as two arc records at its tangent points, as described in the manual. Result.
- **Tangent between Point and Circle**, lower column 4. Selected the circle at (445, 112), then a point at (491, 75). A line joined that point to a tangent point on the lower-right quadrant. Result.
- **Three-Point Circle**, lower column 1. Clicked (290, 240), (316, 219) and (338, 243). A circle passed through all three points. Separate the clicks around the intended circumference. The manual warns that points close to a straight line yield a very large circle. Result.
- **Three-Point Arc**, lower column 2. Clicked (440, 250), (414, 224) and (387, 250). The result is the upper arc through all three points, with the second click at its crown and the inferred centre near (414, 250). The saved third-point arc spans 181°–358° in the native convention. The description on printed p. 4-44 calls the second click the centre. In US-1.29 supply a point the arc should pass through. Result.
- **Concentric Circles**, lower column 3. Selected the top of the lower-left circle at (184, 224), then placed the new circumference at (184, 206). The added circle shares the original centre (184, 252). The manual describes the same command for arcs. Result.
- **Draw Ellipse from Rectangle**, lower column 8. Clicked (145, 212) and (286, 290) for opposite corners. The ellipse fit that box. Ellipse.
- **Ellipse Within a Rectangle**, lower column 9. Clicked (337, 212) and (483, 290). The result includes the tangent-sided rectangle around the ellipse. Both variants.
- **Break Open Circle/Arc**, lower column 6. On the circle centred at (200, 114) with radius 37 px, clicked its top (200, 77) and rightmost point (237, 114). The circle still looked whole. I selected the upper-right quarter with Arrow by clicking at (226, 88) and pressed Backspace. Only that quarter disappeared, establishing that the command split it at the two chosen points. The arc variant's removal alert is documented in the manual, pp. 4-48. Selection, deleted quarter.

- **Trim Line at Circle**, lower column 7. I made a circle centred at (413, 110) with radius 38 px and a horizontal from (354, 110) to (415, 110). I selected the tool and clicked the circle at (413, 72) and the outside part of the line at (361, 110). The line remained intact when checked. The manual, p. 4-49, describes selecting the circle, then clicking the side of the line to retain up to the intersection. The guide retest verified this sequence on two diagonal lines crossing the circumference once. Selecting outside retained the outside portion, and selecting inside retained the inside portion. First attempt and [guide retest](guide-verification.md#trim-line-at-circle).

The reopened [EDGES and CONICS fixtures](../testdata/advanced/README.md) also parsed through the native reader. EDGES stores two 10 mm corner arcs and the two halves of the broken horizontal, whose inner endpoints are one micrometre apart. The conic sample retains both tangent lines and four arcs for the original pair of tangent circles. The Concentric and Break Open variants were tried with circles. The procedures for arcs in those tools are manual-derived.
