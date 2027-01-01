# The .lnd file (3D Landscape 1.0)

Plain text, LF line ends, read as Windows-1252. Reader: `tools/lnd.py` (it reads all the test drawings).

    Landscape 1.0
    <  view    PAINTMASK, GRIDSPACING (ft), GRIDON  >
    <  site    BOUNDS <<0, 0>, <width, length>> (ft), LATITUDE, HARDINESSRATING, SOILPH, SOILTYPE, SOILATTRIB, NORTHVECTOR <x, y>  >
    <  terrain FLAT 1, HEIGHT 0   or   FLAT 0, HEIGHT < h h h ... >  >
    0<TAB>House
    <
      <  common keys  >
      own keys
      1<TAB>Door        (attached items are nested inside their House or Garage)
      < ... >
    >

Keys are `\tKEY:\tvalue`; points are `<x, y>`, lists `[n: <x, y>, ...]`. Numbers are floats that were evidently rounded to about 1/1000 (-0.999756 for -1, NORTHVECTOR drifts in the 4th place between saves).

- Coordinates: feet, origin bottom left, y up. POSITION = top-left corner of the item's box, also for round plants. SIZE = x, y, z.
- Common keys: POSITION, HEIGHTOFFGROUND, SIZE, EXISTING, SQUARE, CIRCULAR, NOTRESIZEABLE, MOVEABLE, MINWIDTH.. MAXLENGTH, SCALEZ, LAYER (drawing order by kind, e.g. Lawn 0, Plant 28, Note 45), MASK, OURPRICE, YOURPRICE, NOTES.
- Shapes add BOUNDSPOLYGON and often POLYGON. House adds HEIGHT, PITCH, ROOFCOLOR, WALLCOLOR (3 x 16-bit RGB), NUMATTACHMENTS. Attached items add SIDE, LOCATION, WIDTH, THICKNESS, BOTTOM, TOP.
- Plants: AGE, PLANTINDEX (0 = Abelia x grandiflora, the first of the alphabetical list of 437). Note: STRING. Sprinkler: RADIUS, STARTSWEEP.
- Type names seen: House, Door, Window, Steps, Downspout, Garage, Garage Door, Road, Sidewalk, Driveway, Property Line, Plant (every tree and shrub), Vine, Hedge, Ground Cover, Lawn, Retaining Wall, Patio, Walkway, Stairs, Fence, Gate, Garden Wall, Raised Bed, Edging, Shed, Trellis, Arbor, Gazebo, Deck, Pool, Planter Box, Bench, Overhead Utility, Underground Utility, WaterMeter, Drain, FloodLight, Sprinkler Head, Fountain, Pond, Boulder, FurnitureSet, BBQ, Planting Bed, Note, Arrow, Bubble, Compass Rose.
- Terrain: `FLAT 0` then heights in feet, column by column (x), y from the bottom: index = column x rows + row. 100 x 80 plot: 357 = 21 x 17 (every 5 ft). 60 x 40 plot: 294 = 21 x 14 (every 3 ft; dig-bl, dig-tr, dig-3br put 1 ft at indices 0, 293, 280). The spacing follows the plot size (seen only for these two), not GRIDSPACING: grid10-t has GRIDSPACING 10 and 357 heights. One click of Dig lowers a point 1 ft.
- PAINTMASK (View menu; 65471 = 0xFFBF at first; a cleared bit hides): 0x02 foliage, 0x08 utilities, 0x10 tools, 0x20 shadows, 0x40 labels (set = shown), 0x80 sprinkler coverage.
- GRIDSPACING feet, GRIDON 0/1. LATITUDE degrees (Shadow Caster; no date or time is stored).
- Local conditions: HARDINESSRATING = 1 << (zone - 1), 0 = Any (zone 4 = 8, zone 10 = 512). SOILPH bits Acid 1, Alkaline 4 (Neutral presumably 2). SOILTYPE Clay 1, Sand 4 (Loam presumably 2). SOILATTRIB Organic 1, Dry 16 (others not tried).
- Locked = `MOVEABLE: 0`. Existing = `EXISTING: 1`. A house note is `NOTES:`. Price typed in a tree's inspector goes to YOURPRICE; OURPRICE stays.
- WALLCOLOR, ROOFCOLOR: red green blue, 0..65535 (8-bit value x 257 for 0 and 255).
- Attached items: SIDE 0 left, 1 top, 2 right, 3 bottom wall; LOCATION = fraction along that wall (from the left or bottom; 1 = corner).
- TYPE is the index in the inspector's list: Patio 0 Concrete, 1 Brick; Fence 1 Picket, 3 Chain Link.
- Sprinkler: RADIUS ft; STARTSWEEP, STOPSWEEP are vectors from the head; both `<0, radius>` = full circle, otherwise water goes counterclockwise from START to STOP.
- NORTHVECTOR: unit vector towards north on the plan; a newly placed compass gives <0, 1>.
- POLYGON of a shape lists corners and side midpoints alternately (8 for a rectangle); splitting a side adds two. BOUNDSPOLYGON is the drawn outline.
- A deleted item leaves nothing. Paste puts the copy 2 ft right and 2 ft down, after the original.
- Saving a reopened file again changes MINWIDTH.. -1 to -0.999756 and the last digits of NORTHVECTOR, nothing else (hous-rs).

## Found while writing files

- Notes on a plan are always bold.
- After opening a very small or very large plot, View > Zoom to Fit Page brings it into the window.
