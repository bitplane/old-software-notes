# EPANET 2.00.12: what has been explored

Sources, marked on each line: **tried** (done in the program, 29 Dec 2026), **help** (only from EPANET2.HLP, text in
`help/EPANET2.txt`, topic tree `help/epanet2.CNT`; tutorial in `help/TUTORIAL.txt`), **forms** (captions read from the
program's resources, `help/forms.txt`). `help/Updates.txt` is the program's change log. Screenshots are in `shots/`.

## For the writer
**Tried, solid:** drawing every object type; the property lists of every object; Group Edit; curve and pattern editors;
analysis option groups and a 24 h run; map views and legends; node table; time series and system flow graphs; status,
energy and full reports; every export and Copy To File; opening .net and .inp; Import > Network and > Map; EMF as backdrop;
Map Options pages; Defaults dialog; Auto-Length; vertices while drawing.
**Only from help:** controls and rules, emitters, sources, water quality runs, calibration data and report, reaction
report, profile/contour/frequency plots, table filters, chart options, printing/page setup, Preferences, backdrop
align, dimensions, overview map, error messages, units, FAQ.
**Open (not tried):** Import > Scenario, Copy To Clipboard, curve/pattern Load and Save, editing or deleting objects and
vertices, map popup menu, zoom/pan/find/query results, animation, running the tutorial.
**Traps, most useful first (all tried unless marked):**
1. With Auto-Length Off (default) every new pipe is 1000 long, whatever it looks like. On: length from map coordinates
   (a pipe from x 2609.03 to 7281.93 got 4672.90). Switch: right-click "Auto-Length Off" in the status bar, "Auto-Length On".
2. Export > Scenario has all six boxes unticked; OK with none ticked writes an empty (0 byte) file.
3. Import > Map only moves nodes that already exist (matched by ID) and adds labels: into an empty project you get
   just the label.
4. A single-period run (Total Duration 0) gives time-series graphs with one value and no line. Set
   Data browser > Options > Times > Total Duration to e.g. 24.
5. A pattern with ID 1 is applied to all demands without assigning it, because the default "Default Pattern" is 1.
6. Contour Plot on the 7-node test network: "Too few nodes to contour."
7. Time Series "Add" adds the selected object again if it is already listed (two identical "Node 4" lines).
8. A table's Copy To copies only the selected cells.
9. The EMF map export includes the legends and the time box that are on screen.
10. A map tool stays selected after placing an object; pipes, pumps and valves need two existing nodes.

## Window and toolbars (tried)
Menu: File Edit View Project Report Window Help. Standard toolbar: New, Open, Save, Print (greyed here), Copy, Delete,
Find, Run, Query, Graph, Table, Options. Map toolbar: Select Object, Select Vertex, Select Region, Pan, Zoom In, Zoom Out,
Full Extent, Add Junction, Add Reservoir, Add Tank, Add Pipe, Add Pump, Add Valve, Add Label.
Status bar: Auto-Length Off/On, flow units (GPM), a tap icon (run status; help), zoom %, X,Y.
"Network Map" window, "Browser" window with tabs Data and Map. A new map is 0..10000 both ways.

## Drawing (tried)
- [x] Junction / Reservoir / Tank: choose the button, click the map. The tool stays selected for more.
- [x] Pipe / Pump / Valve: click start node, then end node. Clicks on empty map in between make vertices (bends).
- [x] Label: click, type, Enter.
- IDs: nodes and links are numbered separately, each in order of creation (nodes 1-7; pipes 1-5, pump 6, valve 7).
- Pointing at an object shows a hint such as "Junction 1" (with "#N/A psi" under it when a pressure view is on).
- [ ] Select Vertex tool, right-click menu (forms): Copy, Paste, Delete, Reverse, Vertices, Properties; on the legend or
  map: Node Legend, Link Legend, Time Legend, Backdrop, Options; vertex mode: Add Vertex, Delete Vertex, Quit Editing.

## Property Editor (tried: double-click object; single click others; click a value then Down to scroll; `*` = required)
- **Junction:** *Junction ID, X-Coordinate, Y-Coordinate, Description, Tag, *Elevation(0), Base Demand(0), Demand
  Pattern, Demand Categories(1), Emitter Coeff., Initial Quality, Source Quality; results: Actual Demand, Total Head,
  Pressure, Quality (#N/A until a run). (The Demand Pattern row is between Base Demand and Demand Categories; seen in
  Group Edit, it fell between two screenshots.)
- **Reservoir:** *Reservoir ID, X, Y, Description, Tag, *Total Head(0), Head Pattern, Initial Quality, Source Quality;
  Net Inflow, Elevation, Pressure, Quality.
- **Tank:** *Tank ID, X, Y, Description, Tag, *Elevation(0), *Initial Level(10), *Minimum Level(0), *Maximum Level(20),
  *Diameter(50), Minimum Volume, Volume Curve, Mixing Model(Mixed), (Mixing Fraction, help), Reaction Coeff.,
  Initial Quality, Source Quality; Net Inflow, Elevation, Pressure, Quality.
- **Pipe:** *Pipe ID, *Start Node, *End Node, Description, Tag, *Length(1000), *Diameter(12), (*Roughness 100: from
  Defaults), Loss Coeff.(0), Initial Status(Open), Bulk Coeff., Wall Coeff.; Flow, Velocity, Unit Headloss, Friction
  Factor, Reaction Rate, Quality, Status.
- **Pump:** *Pump ID, *Start Node, *End Node, Description, Tag, Pump Curve, Power, (Speed, help), Pattern, Initial
  Status(Open), Effic. Curve, Energy Price, Price Pattern; Flow, Headloss, Quality, Status.
- **Valve:** *Valve ID, *Start Node, *End Node, Description, Tag, *Diameter(12), *Type(PRV), (*Setting, help),
  Loss Coeff.(0), Fixed Status(None); Flow, Velocity, Headloss, Quality, Status.
- **Label Editor:** Text, X-Coordinate, Y-Coordinate, Anchor Node, Meter Type(None), Meter ID, Font(Arial, "..." button).

## Data browser categories (tried)
Junctions, Reservoirs, Tanks, Pipes, Pumps, Valves, Labels, Patterns, Curves, Controls, Options; buttons Add, Delete, Edit.
- [x] **Curve Editor:** Curve ID, Description, Curve Type (PUMP), Equation, Flow/Head table, graph, Load..., Save...
  One point 600 gpm, 150 ft gave "Head = 200.00-0.0001389(Flow)^2.00". Assign: pump's "Pump Curve" = 1. (e01)
- [x] **Pattern Editor:** Pattern ID, Description, multipliers per Time Period (1:00 hrs), bar chart "Avg. = 1.00",
  Load..., Save... Entered 0.5 1.0 1.5 1.0 0.8 1.2; it repeats every 6 h. (h02)
- [ ] Controls editor (help: Controls Editor, Simple Controls, Rule-Based Controls, Rule Format).
- Options > **Hydraulics** (o-hyd, d2): Flow Units GPM, Headloss Formula H-W, Specific Gravity 1, Relative Viscosity 1,
  Maximum Trials 40, Accuracy 0.001, If Unbalanced Continue, Default Pattern 1, Demand Multiplier 1.0, (Emitter
  Exponent, Status Report: help).
- **Quality** (o-qual): Parameter None, Mass Units mg/L, Relative Diffusivity 1, Trace Node, Quality Tolerance 0.01.
- **Reactions** (h03 seen): Bulk Reaction Order 1, Wall Reaction Order First, Global Bulk Coeff. 0, Global Wall Coeff. 0,
  Limiting Concentration 0, Wall Coeff. Correlation 0.
- **Times** (o-time2), Hrs:Min: Total Duration 0, Hydraulic Time Step 1:00, Quality Time Step 0:05, Pattern Time Step
  1:00, Pattern Start Time 0:00, Reporting Time Step 1:00, Report Start Time 0:00, (Starting Time of Day, Statistic: help).
- **Energy** (o-ener): Pump Efficiency (%) 75, Energy Price/kwh 0, Price Pattern, Demand Charge 0.

## File menu
- [x] New; Open (Alt+F, O; .net and .inp both open); Save; Save As.
- [x] Import > Network (.inp): whole network back, title shows the .inp name. [x] Import > Map (.map): see trap 3.
  [ ] Import > Scenario (help: Importing a Scenario).
- [x] Export > Network: .inp text. [x] Export > Scenario: dialog "Export Scenario", Data to Export: Nodal Demands, Pipe
  Diameters, Pipe Roughness, Initial Quality, Reaction Coefficients, Controls; Notes box. Text file (.scn). (j04)
- [x] Export > Map: dialog "Map Export": Text File (.map), Enhanced Metafile (.emf), Drawing Exchange File (.dxf) with
  "Draw Junctions As:" Open circles, Filled circles, Filled squares. (j05, j06)
- [ ] Page Setup (forms: Margins tab - Paper Size, Orientation, margins, Printer...; Headers/Footers tab - header,
  footer, alignment, page numbers), Print Preview, Print: greyed here (no printer).
- [ ] Preferences (forms): General - Bold Fonts, Blinking Map Hiliter, Flyover Map Labeling, Confirm Deletions,
  Automatic Backup File, Temporary Directory; Formats - decimals per node and link parameter.
- [x] Exit (Alt+F, X).

## Edit menu
- [x] Copy To: dialog "Copy" ("Copy Network Map" / "Copy Network Table"): Copy To Clipboard/File, Copy As Bitmap,
  Metafile, Data (Text) (map: first two; table: text only). File: .bmp and .emf made of the map, text of a table.
- [ ] Select Object, Select Vertex, Select Region. [x] Select All (dashed outline round the map).
- [x] Group Edit: "For all [Junctions|Pipes] within the outlined area", "with [property] [Equal To] value" (optional),
  "[Replace|Multiply|Add] [property] with/to [value]". Junction properties: Tag, *Elevation, Base Demand, Demand Pattern,
  Emitter Coeff., Initial Quality. Result box "5 Junctions were updated." Needs a selected region first (help).

## View menu
- [ ] Dimensions (forms: Lower Left and Upper Right X/Y, Map Units Feet/Meters/Degrees/None, Auto-Size).
- [x] Backdrop > Load (filter: bmp, emf, wmf): loaded `demo.emf`; [ ] Unload, Align, Show.
- [ ] Pan, Zoom In, Zoom Out, Full Extent (help: Zooming/Panning the Map).
- [x] Find: "Map Finder" window: Find Node/Link/Sources, ID, Adjacent Links, Find (d5, opened only).
- [x] Query: window with "Find Nodes with" / Elevation / Below / value / Submit (d6, opened only).
- [ ] Overview Map, Legends > Node/Link/Time/Modify, Toolbars > Standard/Map.
- Legend editor opens by right-clicking a map legend (seen, d7; forms: Equal Intervals, Equal Quantiles, Color Ramp...,
  Reverse Colors, Framed).
- [x] Options (also toolbar button): "Map Options" (mo1-7): Nodes (Node Size 3, Proportional to Value, Display Border,
  Display Junctions); Links (Link Size 1, Proportional to Value); Labels (Display Map Labels, Use Transparent Text, At
  zoom of 100); Notation (Display Node ID's, Node Values, Link ID's, Link Values, Use Transparent Text, At zoom of 100,
  Font Size 7); Symbols (Display Tanks, Pumps, Valves, Emitters, Sources, At zoom of 100); Flow Arrows (None, Open,
  Filled, Fancy; Arrow Size 5; At zoom of 100); Background (four colour buttons: white, white, grey, black here).

## Project menu
- [x] Summary (d3): Title, "Use as header for printing", Notes, Statistics (counts, Flow Units, Headloss Formula).
- [x] Defaults (n2, d1, d2): tabs ID Labels (ID Prefix per object, ID Increment 1), Properties (Node Elevation 0, Tank
  Diameter 50, Tank Height 20, Pipe Length 1000, Auto Length Off, Pipe Diameter 12, Pipe Roughness 100), Hydraulics
  (above); "Save as defaults for all new projects".
- [ ] Calibration Data (help: Calibration File), Analysis Options (same as browser Options; help).
- [x] Run Analysis: "Run Status" box "Run was successful." A time box "Day 1, 12:00 AM" appears on the map.

## Map tab of the browser (tried)
Nodes: No View, Elevation, Base Demand, Initial Quality, and after a run Demand, Head, Pressure, Quality. Links: No View,
Length, Diameter, Roughness, Bulk Coeff., Wall Coeff., Flow, Velocity, (Unit Headloss, Friction Factor, Reaction Rate,
Quality: help). Time: "Single Period" or the report times; animation buttons and speed slider (not tried).
Pressure view legend 25/50/75/100 psi, colours blue to red. (f05)

## Report menu
- [x] Table: "Table Selection" (Type: Network Nodes, Network Links, Time series for node/link; Columns; Filters). Node
  table columns: Demand GPM, Head ft, Pressure psi, Quality. Single period test values: Junc 1 100/841.78/61.43, Junc 5
  100/840.16/60.73, Resvr 6 -647.45/700/0, Tank 7 147.45/840/4.33. Before a run the table shows Elevation, Base Demand,
  Initial Quality. (g01, g02)
- [x] Graph: "Graph Selection": Time Series, Profile Plot, Contour Plot, Frequency Plot, System Flow; Object Type
  Nodes/Links; Parameter; Time Period; list with Add, Delete, Move Up, Move Down (add = select object on map, then Add).
  Time series (i02) and System Flow Balance, Produced and Consumed (i03), drawn. Contour: trap 6.
- [x] Status (j01): "Status Report" header and analysis begun/ended times. [x] Energy (j02): tabs Table, Chart; per
  pump Percent Utilization 100, Average Efficiency 75, Kw-hr/Mgal 625.48, Average Kwatts 22.48, Peak 23.02, Cost/day 0
  (24 h run), Total Cost, Demand Charge.
- [x] Full: asks for a file name, writes the text report (`testdata/demo-full.rpt`).
- [ ] Calibration, Reaction (help), Options (chart/table options for the current window).

## Window and Help
- [x] Window > Close All (closes reports, graphs, tables; map stays). [ ] Arrange.
- [ ] Help Topics, Units, What's New, Tutorial (the .HLP files convert; not opened in Wine). About: see `../try.md`.

## Quirks of the screen here (Wine, not the program)
Escape does not close its dialogs (use Cancel). Under openbox clicks in dialogs missed; a Wine virtual desktop fixed it.
