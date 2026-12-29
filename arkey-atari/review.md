# Review notes: guide.md for the ARKEY CAD 1.30 demo (29 December 2026)

Two sessions: the first explored (marks in `explored.md`), the second finished, wrote the guide and followed its first drawing.

## Followed in a freshly started program, as written in the guide
Heights 0/2500, Rectangle and Circle with Opt. > Numeric, Elem Info (6.000 m2, 15.000 m3, 10.000 m), Perspect, Save Hidd `FIRST` (files written; kept as `testdata/BOXCYL.*`), Prsp > Plan. All as described. Also retried there: Rotate with a click below (180 degrees), Delete of a circle, Proj. Lib selector (`*.DIR`, prefilled `COMPLIB.DIR`).

## Seen once only: retry these
Repeat (with zero Z and rotation), Chnge Prop, Angle, Scale, New Centre, <<, Shift/Pan, New Origin, Prot. Layers On, Act.Layer with layers off/on, Opt. Horizontal, Translate, Copy, Save Degas.
- Vertical: the point landed straight above the previous one but no line appeared.
- Part list: made in session one (`testdata/OURKIT.lst`), **not reproduced** in the walkthrough session: retry the guide's steps. Choosing Util > Part List while the sink still waited for its direction click opened no file selector.
- MONZA sink `2010`: drawn only after a second click, which turned it (seen once; probably a matter of component type). Also once: `Component does not exist!` for 2010 after loading MONZA.DIR in a used session.
- Summ. Lib after loading a library: the number field showed a single digit; the list was not stepped through.

## Only from the program's texts or menu names
Insert Cmp, Chnge Comp, Edit > Point/Group/Component/Insert/Undo Ins./Split Comp, Opt. Intersect to Mid-point, Mid point, Add Draw, Main Lib, Load Tab, Quit's question, Accur/RefTHght prompts, Grid y, most Par2 switches, component types 0-5, error messages not listed as seen, HIDDEN.TTP, ARQUANT.PRG, PLOT.PRG. The `.TAB` and `.lin/.pln` layouts were read from the files.

## Not tried or unresolved
- Arc: draws nothing with any order tried.
- HIDDEN.TTP, ARQUANT.PRG and PLOT.PRG not run.
- Grid Lock off and Polar on changed nothing in the read-out. Elevation showed nothing on a flat drawing.
- Semi Hidd: no difference on two boxes. Textind, RefTHght, Grid, SnapAcc: no new value entered.
- Numeric: in a run where a stray point had been placed first, `0,0` landed about 300 mm above the origin. In clean runs each new command counted from the origin.

## Readers
All read without error with `tools/lin2svg.py` (BOXCYL 53 lines, BOXPAR 4, BOXPERS 7, KNOWN 7, LOWPERS 9, BOXPLAN none, as expected) and `tools/pi3.py` (`SHAPES.PI3`).
