# Review notes for guide.md (writer stage, 29 Dec 2026, Wine virtual desktop in tools/box)

## Followed in the program from the guide
The first-network walkthrough, start to finish: draw, set values, pump curve (equation as quoted),
run (39.08 / 34.68 / 36.86 psi, pump 328.11 GPM, tank +78.11 GPM), table, map colouring, 24 h run,
tank pressure graph (4.33 to about 8.6 psi), Save As, Exit, restart, Open. Values came back.
Corrected on the way: a single click on another node sends the Property Editor behind the map
(double-click instead); the editor keeps its scroll position (values went into wrong rows);
the selected object is pre-listed in Graph Selection; map colouring was not restored on reopening.
Also seen then: Query "Elevation below 158" -> "3 items found"; animation play.

## Also tried in this stage (once each)
- Preferences: both pages opened, defaults read; nothing changed.
- Delete with confirmation (junction 4 took pipes 3 and 4); drag a node; Copy/Paste of junction
  properties (elevation checked); property edit.
- Right-click menus on a link, empty map and in vertex mode; Add Vertex, Insert, drag a vertex,
  Delete key. Insert appeared to put the new point on the link, not at the pointer.
- Simple controls "LINK 6 CLOSED AT TIME 6" / "OPEN AT TIME 12" on demo.net: full report shows
  pump closed 6:00-11:00, open at 12:00.
- Chlorine run on demo.net (reservoir initial quality 1, bulk -1, 24 h): reaction report pie chart.
  With coefficient 0: "No reactions occurred".
- Import > Scenario demo.scn: a demand changed to 500 went back to 100.
- Reader notes/tools/epanet_net.py ran cleanly on all four testdata .net files.

## Only from the help, tutorial or program captions
Rule-based controls, clocktime/condition forms of simple controls, emitters, sources, age and trace
runs, calibration, printing and page setup, backdrop align/show/unload, dimensions, overview map,
table filters and sorting, graph options and zooming, profile/frequency plots, legend editor,
Reverse, Select Region and deleting a group, curve/pattern Load and Save, browser Add,
partial network import, units, error numbers, FAQ recipes.

## Not tried
Copy To Clipboard; Find results; curve/pattern Load and Save; Find Sources; Window > Arrange;
running on real Windows; opening the .HLP files in Wine (the guide says "may not open").
The download address comes from info.json and was not fetched in this stage.

## For a reviewer to retry
Vertex adding (where Insert puts the point); whether the editor really hides on a single click on
Windows; DXF junction symbol choice (mouse clicks on the radio buttons failed in the save test).
The wine command lines in the guide are the plain form of what was used (the runs here used a
separate prefix and a sandbox).
