# What was explored (screenshots stayed in the work folder, shots/)

## For the writer
- Traps: Add Point is one-shot; Extrude/Clone need a drag to show; surfaces are
  per view; Multi Obj tab does not change the left button until an icon is
  clicked (my first "object move" moved one point); Ctrl+Z is camera zoom.
- Screenshots: work folder shots/ (e*, f*, g*, sh*.png).

## Tried
- [x] Start, language, About (2.9); New, Save As, Open, reopen after restart
- [x] Vase walkthrough word for word again, saved, restarted, reopened (e03-e08)
- [x] Insert nine shapes; Text; Model > Translate, Scale; Change Name; New object
- [x] Add Point; Select All; Lathe
- [x] F key and Show > Surface: surface shaded, per view (e06, e09)
- [x] Light > Enable Light: lit preview (e12). View and Show menu entries (e07, e11)
- [x] Right drag turns, middle drag pans (e13, e14); R status box opens a menu
      (g4); F1 = top view, sent by keycode (g3)
- [x] Third view button enlarges and restores (e17)
- [x] Free Hand: even points, 9 saved, 3 coincident (e15)
- [x] Knife: drag across adds a point; click does nothing (e18, e19)
- [x] Peak: corner; vertex flag becomes 1 (e20). Undo entry "Undo (Patch) Peak"
- [x] Extrude then drag: joined copy (e28, e29). Clone then drag (e32)
- [x] Edit > Copy, Array: 3 extra copies at Y +2,+4,+6 (e33, e34)
- [x] Camera, Multi Obj, Light, Mat. Axis, Render toolbars seen (e35-e41)
- [x] Light: New, position typed (e38, f02); Material: New, tree, pigment types,
      colour, assign to object, object colour box (e39-e50)
- [x] POV export with light and material; POV-Ray 3.7 fails on radiosity block,
      renders without it; light z sign puts it behind (render/)
- [x] Import sPatch with Import Setting; File > Insert with Select Insert Info
      (f10-f14); Window menu entries (f16)
- [x] Help > Edit Shortcut Key: all keys and modifiers read (k1.png)
- [x] hama.ini, hama_shortcut.ini, hama_opengl.ini read

## Tried without effect
- [ ] Translate CP: one drag on a selected point, no handles, no undo entry
- [ ] Delete Select Edge on a rectangle selection of two points: no change
- [ ] Multi Obj translate drag: no change; Multi Object menu grey with one object
- [ ] Mat. Axis sphere mapping clicked: nothing visible

## From the program's menus or resource texts only
- [ ] Round, Noise, Set Curve Weit, Delete points/curve, Subdivide, Create Point,
      Flip, Align, Shift Position, Select menu except All, Cut/Paste
- [ ] Popup menu (Fit, Memo, Save Clipboard), Grid Setting, background image
- [ ] Import .mdl, Render tab buttons, OpenGL Setting, Polygon Object menus

## Tried for testdata/fine (scripts: tools/data-*.sh)

- [x] Flip X/Y/Z, typed Translate/Rotate/Scale (boxes stop at +-10000),
      Create Point, Text with font box, Array with Rotate and Translate
- [x] Peak, Round, Set Curve Weit (drag up raises the weight), Subdivide
      Select Curve (box: count and "Only Select Part"; 3 gave 2 new points on
      one edge), Delete Select Points, Delete Select Curve, Hide Selection
- [x] Object New, Copy, Delete (asks "delete NAME?"), etc. menu: Blend All,
      Show / Export / Enable Edit Only Select Object
- [x] Light types, Shadowless, colour; pigment types; Use Finish; View Setting
- [x] Select tool: a rectangle over selected points unselects them
- [x] "disable edit" ticked greys Extrude, Clone, delete, Peak, Round; they
      come back when unticked
- [ ] Those buttons also stayed greyed once, through New and Open, until a
      restart, after Set Curve Weit, Noise and Align Points had been clicked:
      cause not found
- [x] Shift Position, Move Min To 0, worked on a Plane moved to 2,1,1. Twice on
      other shapes OK answered "Please enter a number"; Align Points showed the
      same message
