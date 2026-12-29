# RiscCAD Professional 8f demo: how to start, drive and stop it (workshop note)

RISC OS 5 in RPCEmu, in the box, display :184. The emulator and RISC OS come from `programs/3d-editor/setup` (read only, copied).

    export SHOP=<the workshop folder>          # inside the box HOME/tmp is the work area, so W needs no setting
    tools/box env SHOP=$SHOP timeout 200 bash $SHOP/programs/risccad-demo/new/notes/tools/setup.sh   # once
    tools/box env SHOP=$SHOP timeout 120 bash ~/tmp/oldcad-box/oc-learn-risccad-demo/tools/fresh.sh  # (re)start, ~40 s
    tools/box timeout 90 python3 ~/tmp/oldcad-box/oc-learn-risccad-demo/tools/a.py c:897,757 w:3 s:x  # drive + picture
    tools/box env SHOP=$SHOP timeout 30 bash ~/tmp/oldcad-box/oc-learn-risccad-demo/tools/stop.sh all

`setup.sh` was put together from the commands used and has not itself been run as one script.
Machine note with more on RISC OS: `riscos.md` of the batch (same content as above plus key names).

## Driving (a.py)
`c:X,Y` Select, `n:X,Y` Menu (middle), `a:X,Y` Adjust (right), `g:X1,Y1,X2,Y2` drag, `k:Control_L+a`, `t:text`, `w:secs`, `s:name` (to).
Screen 1024x800; the top 20 lines are RPCEmu's own menu.

## Getting a drawing window ready
1. `fresh.sh`. RiscCAD's icon (a bolt) is on the right of the icon bar, at 897,757. The Drawings window covers it: drag that window up by its title (695,523 -> 695,200).
2. Select on the icon: blank A3 drawing `Untitled1 at 100%`.
3. Drag the Snap window right (`g:44,150,975,150`), then click in the drawing (`c:700,400`): the help bar gets a grab strip at its left.
   Drag it to the bottom (`g:7,60,7,710`). Click in the drawing again before typing.
4. Toolbar (help bar at bottom, x): Save 33, Zoom 64, Print 97, Layers 135, Drawing setup 167, Line style 199, Grid 237, Cut 275, Copy 307, Paste 340, Library 377, layer name box 515, layer menu 642; y=723.
   Tools window: Point 23,55  Line 53,55  Circle 23,85  Arc 53,85  Text 23,115  Dimension 53,115  Enquire 23,145  Edit 53,145  Select 23,175  Construction 53,175.
5. **Adjust** on a tool icon opens its toolbox (at the top, from x=82).

## Menu positions
`n:400,300` in the drawing, then: Drawing row y=310, Style 330, Select 350, Transform 370, Windows 390, Utilities 410; arrow at x=473.
`m:440,ROW m:473,ROW` opens the submenu (x 480-665).

## Second explore agent
`ready.sh` (copy to the work folder top and run in the box) restarts and leaves a blank drawing with windows out of the way. `dr.py` = `a.py` plus `P:x,y` (Select at paper mm, 100 % view: px = 1+5x, py = 41+5(297-y)), `A:`/`N:` Adjust/Menu there, `X:x,y` (typed coordinates), `CLR` (delete everything). `NEW` does not work when a toolbox covers the window's close icon. `sheet.py OUT SCALE NAMES...` joins pictures. Both go beside `a.py` in the work folder's `tools/`.
Menu at `n:400,400`: rows Drawing 410, Style 430, Select 450, Transform 470, Windows 490, Utilities 510 (arrow x 473). Select submenu (x 522, arrow 620): Move by row 602.

## Writer session
`tools/f.py` (copy beside `a.py`): `P:` Select at paper mm, `C:` Ctrl+Select (reference point), `H:` hold Select (move),
`J:` Adjust, `T:n` Transform box n. `sh.py OUT NAMES...` makes a sheet. `fresh.sh` now drags the Drawings window off the
icon bar and retries until a blank drawing shows. Toolboxes stack at x 101, y 55 (icons 30 apart). Adjust at the Snap
window position changes the snap, so end a line chain with Adjust elsewhere. A drawing window at its first position has
its close icon under the Tools window: drag to 800,30, then close at 230,30.
