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
- Terrain: 357 heights in feet for a 100 x 80 plot = 21 columns x 17 rows (a point every 5 ft), column by column, y from the bottom. Not checked for other plot sizes or grid spacings.
- PAINTMASK: 65471 with Show Labels off, 65535 with it on (so bit 0x40 = labels). Other bits not tried.
