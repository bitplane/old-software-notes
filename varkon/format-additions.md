# The files of Varkon 1.15B (Linux, 1997)

Varkon by Microform AB, Örebro. A drawing is a program in the language MBS, and the shapes are what comes out when it runs. A drawing is called a job.

## Where this comes from

- **The program.** `VARKON.gz`, 1,276,371 bytes, sha256 `ff847776d86c12c9ec84c52dfb782bdfbc95591f124c272d4086460c9e10f134`, from the cover disc of the German magazine CHIP: [DiscMaster item 12772](https://discmaster.textfiles.com/browse/12772/), path `11000.zip/AOLDLs/CHIP [Top-Software  Aktuell]/VARKON.gz`. Its README is dated 1997-05-19 and calls it a restricted version for evaluation only, free to use and copy for that.
- **The freed source.** [SourceForge project varkon](https://sourceforge.net/projects/varkon/), folder `varkon_1.18A` (Örebro University, 2004), `varkon_sources_1.18A.tar.gz`, sha256 `74c9f522930dd0a1b5d723e9a8edd496446aec9d6e180fcacb0d5528898dacf9`. The database library `DB` is under the Library GPL. Manuals: `m_man.zip` `b7aa6608d797c9a43aac83c6a1c5dafbd4139b982f7c92ae74075d1f570f9526`, `v_man.zip` `4372241ef790f9d3275246ad71db1c6a99b7cdb50bf3c2a5f10cd0d5c3228ee7`.
- We never took the 1.15B program apart.

The marks say how sure a statement is.

| Mark | Means |
|---|---|
| **C** | checked in 1.15B: we changed one thing in a drawing and compared the files, or drew the file and laid it over the program's screen |
| **R** | our reader relies on it for about 60 jobs, and they all come out to the last byte |
| **F** | the name or meaning is from the freed 1.18A source. The bytes in 1.15B fit it |
| **S** | seen, but never varied |
| **G** | a guess |

`varkon.py`, beside this file, reads all of this. Laid over the screen, 33 of the 55 jobs that have solid lines agree to 99% or better both ways: ours within two pixels of the program's, and the other way round. In the other 22 it's pale pens, shading, axis arrows, a covering window, or the few straight steps in which Varkon draws a curve. At least 96% of our lines are on the program's in all of them but `pens`, where the test misses the pale colours.

## Which file holds what

| File | Holds | Needed to draw? |
|---|---|---|
| `NAME.RES` | the shapes: every line, arc, curve, surface, text, dimension and part, with its numbers worked out | yes, and it's enough |
| `NAME.MBO` | the compiled program | no |
| `NAME.JOB` | the settings: views, windows, level names, which levels are hidden, current pen and so on | for views and hidden levels |
| `NAME.RIT` | a drawing made in drafting mode (`-r`), which has no program. The layout is that of `.RES` **C** | yes |
| `NAME.MBS` | the program as text. Only there if someone writes one out or keeps the text | no |
| `NAME.PLT`, `NAME.DXF` | exports | no |

**A reader doesn't have to run the program.** What you lose with `.RES` alone:

- the loops, conditions and formulas, so a change to one number can't be followed through;
- the parameters of the job itself: names, prompts and defaults. Those of the *parts* in it are in `.RES`, but without their names;
- which position was taken from which other shape (`endp(#1)` becomes a plain coordinate);
- level names, hidden levels, views and windows, which are in `.JOB`.

Comments are in none of the files. The compiler drops them, and the text that the program shows you is worked out from `.MBO`. **C**

Jobs find library parts as `.MBO` files in the project's `lib` folder. `.RES` has the parts' shapes in it, so the library isn't needed for drawing. **C**

### What a changed measurement does

We ran `line3` with width 80, changed the parameter to 95 and ran it again (`line3w`). **C**

- `.MBO`: the default value of the parameter and the date change. Nothing else.
- `.RES`: every coordinate that depends on it is new. The objects keep their numbers and their addresses, because the whole database is built from the start. The "made" date stays the first one.
- `.JOB`: the date, and the stored window of the view.
- If the number changes how often a loop runs, `.RES` has more or fewer objects. A seed tray of 330 mm had 8 holes and one of 210 had 5, all from the same statement.

After a second run in one session the main ID table can be followed by **leftovers of the earlier drawing**, see below.

## Basics

- Little-endian. `s2` and `i4` are signed integers of 2 and 4 bytes, `f4` and `f8` are IEEE floats.
- Records are C structures from a 32-bit Linux compiler: `f8` begins on a multiple of **4**, not 8. **R**
- Bytes between fields and unused ends of strings hold whatever was in memory. Don't read anything into them.
- Text is one byte a character, Latin-1. Of the codes 160 to 255, font 0 draws only Ä Å Ö ä å ö (196, 197, 214, 228, 229, 246). Others such as é and ü are kept in the file but nothing is drawn for them. **C** (`text_high`, `text_acc`)
- Lengths have no unit. The manual thinks in mm. Angles are in degrees, counterclockwise. **C**
- X to the right, Y up, Z towards you. The `iso` view has Y upright. **C**

## The system block

68 bytes. It starts a `.JOB`, follows the pages in `.RES`, and is at byte 40 of an `.MBO`.

| offset | field | type |
|---|---|---|
| 0 | `serial` | s2 |
| 2 | `ver` | s2 |
| 4 | `rev` | s2 |
| 6 | `level` | chars × 1 |
| 8 | `year_c` | s2 |
| 10 | `mon_c` | s2 |
| 12 | `day_c` | s2 |
| 14 | `hour_c` | s2 |
| 16 | `min_c` | s2 |
| 18 | `year_u` | s2 |
| 20 | `mon_u` | s2 |
| 22 | `day_u` | s2 |
| 24 | `hour_u` | s2 |
| 26 | `min_u` | s2 |
| 28 | `sysname` | chars × 9 |
| 37 | `dummy` | chars × 5 |
| 42 | `opmode` | s2 |
| 44 | `mpcode` | s2 |
| 46 | `release` | chars × 9 |
| 55 | `version` | chars × 9 |
| 64 | `crypt` | u4 |

68 bytes.

- Version 1, revision 15, level `A`, serial 1000. In `.MBO` the level is `a` for modules changed from the menus or with the editor. **S**
- Years count from 1900, so 2026 is 126. Month 0 means no date. `_c` is made, `_u` is changed.
- `.JOB` and `.RES` have only the first date, `.MBO` usually only the second. Modules compiled on the command line have none. **C**
- `sysname`, `release` and `version` are what `uname` said on the machine: "Linux", a kernel number, a build number. They're cut to 8 letters.
- `opmode` is 12 in a normal job's `.JOB` and `.RES`, 2 in drafting mode and 0 in `.MBO`. `mpcode` was always 0. `crypt` was always `a7 3e 1b 03`. **S**

## `.RES` and `.RIT`

### Outline

| Part | Bytes |
|---|---|
| `pf`, i4: where the pages end | 4 |
| pages of 1024 bytes | `pf` - 4 |
| system block | 68 |
| page data, below | 36 |
| data page s2, free place in it s2, ID page s2, highest object number s2, root address i4 | 12 |
| page table: 256 entries of 8 bytes | 2048 |

**To recognise one:** `pf` - 4 is a multiple of 1024, and at `pf` there are serial, version 1, revision 15 and a letter. **R**

An entry of the page table is an i4 and a byte. If the byte is 1, the page is used and the i4 is **minus** its place in the file. If it's 0, the i4 is -999999. Three junk bytes follow. **C**

Everything points with **logical addresses**. Address `a` is byte `a mod 1024` of page `a div 1024`, and the page table says where that page is. Records run over the end of a page into the next page number, which may be somewhere else in the file. **R**

Page data:

| offset | field | type |
|---|---|---|
| 0 | `pagsiz` | s2 |
| 2 | `logmax` | s2 |
| 4 | `logusd` | s2 |
| 6 | `fysmax` | s2 |
| 8 | `fysusd` | s2 |
| 12 | `pfsiz` | i4 |
| 16 | `pfcnt` | i4 |
| 20 | `wrcnt` | i4 |
| 24 | `rdcnt` | i4 |
| 28 | `ipgnum` | s2 |
| 30 | `dpgnum` | s2 |
| 32 | `datofs` | s2 |

36 bytes.

The program shows these numbers under analysis, system, gm-data. They agree. **C**

Unused bytes in data pages are `0x81`. **R**

### Objects are found by number

The ID table is at logical address 0, one i4 for each object number from 0 to the highest. -1 means the number was never used. **-2 means the object was erased** by hand. **C**

Each statement in the program has a number, written `#7`. A statement in a loop runs many times and makes `#7.1`, `#7.2` and so on. The table points to the **last** of them, and each has a pointer to the one before. **C** So the pair (`seq`, `ord`) says which statement made a shape and in which pass. Statement `seq` is the one with that number in `.MBO`. That's the whole link between shape and program, and it's enough.

Draw in the order of the table, and the passes from the first to the last.

**Leftovers.** The page with the table isn't cleared before a second run. After its end there may be records of the drawing as it was before. Read only what the table points to. One of our files had 776 such bytes. **C**

### Head of every object

| offset | field | type |
|---|---|---|
| 0 | `type` | s2 |
| 4 | `p_ptr` | i4 |
| 8 | `n_ptr` | i4 |
| 12 | `seq` | s2 |
| 14 | `ord` | s2 |
| 16 | `vers` | s2 |
| 20 | `g_ptr` | i4 × 3 |
| 32 | `blank` | i1 |
| 33 | `hit` | i1 |
| 34 | `pen` | s2 |
| 36 | `level` | s2 |

40 bytes.

- `type`: see the next table. `n_ptr`: the same statement's shape from the pass before, or 0.
- `seq` and `ord`: number and pass.
- `vers`: a negative number that depends on the kind of object: -2 for arcs, curves and texts, 0 for parts, groups and transforms, -1 for others. **S**
- `blank`: 1 is hidden. `hit`: 1 can be picked, junk for groups. **C** for `blank`
- `pen`: 0 is the background colour, so it can't be seen. 1 to 11 are colours from the settings file. **C** Higher numbers are kept too. **C**
- `level`: 0 to 1999. **C**

### Objects

Offsets count from the start of the record. All coordinates are in **the basic system**, the one of the job, also for shapes inside parts and for shapes drawn in a system of their own. Nothing has to be turned or moved for drawing. **C** The field `csys` only says in which system the shape was made, and 0 is the basic one.

| type | object | bytes | fields after the head |
|---|---|---|---|
| 0 | transform | 172 | 40 `mat` f8×16, 168 `csys` i4 |
| 1 | point | 68 | 40 `at` f8×3, 64 `csys` i4 |
| 2 | line | 104 | 40 `font` s2, 44 `dash` f8, 52 `p1` f8×3, 76 `p2` f8×3, 100 `csys` i4 |
| 4 | arc | 112 | 40 `font` s2, 44 `dash` f8, 52 `x` f8, 60 `y` f8, 68 `r` f8, 76 `a1` f8, 84 `a2` f8, 92 `length` f8, 100 `nseg` s2, 104 `seg` i4, 108 `csys` i4 |
| 8 | curve | 84 | 40 `font` s2, 44 `dash` f8, 52 `length` f8, 60 `nseg` s2, 64 `seg` i4, 68 `plane` i4, 72 `csys` i4, 76 `ngraph` s2, 80 `graph` i4 |
| 16 | surface | 184 | 40 `kind` s2, 42 `font` s2, 44 `dash` f8, 52 `nu` s2, 54 `nv` s2, 56 `ngu` s2, 58 `ngv` s2, 60 `table` i4, 64 `csys` i4, 68 `nwire` s2×6, 80 `wire` i4×6, 104 `uorder` i4, 108 `vorder` i4, 112 `nku` i4, 116 `nkv` i4, 120 `ku` i4, 124 `kv` i4, 128 `cpts` i4, 132 `box` f8×6, 180 `boxflag` s2 |
| 32 | text | 112 | 40 `at` f8×3, 64 `font` s2, 68 `height` f8, 76 `width` f8, 84 `slant` f8, 92 `angle` f8, 100 `n` s2, 104 `str` i4, 108 `csys` i4 |
| 64 | hatch | 80 | 40 `font` s2, 44 `dash` f8, 52 `dist` f8, 60 `angle` f8, 68 `n` s2, 72 `lines` i4, 76 `csys` i4 |
| 128 | ldim | 140 | 40 `p1` f8×3, 64 `p2` f8×3, 88 `p3` f8×3, 112 `way` s2, 116 `arrow` f8, 124 `size` f8, 132 `digits` s2, 134 `auto` i1, 136 `csys` i4 |
| 256 | cdim | 140 | 40 `p1` f8×3, 64 `p2` f8×3, 88 `p3` f8×3, 112 `way` s2, 116 `arrow` f8, 124 `size` f8, 132 `digits` s2, 134 `auto` i1, 136 `csys` i4 |
| 512 | rdim | 144 | 40 `p1` f8×3, 64 `p2` f8×3, 88 `p3` f8×3, 112 `r` f8, 120 `arrow` f8, 128 `size` f8, 136 `digits` s2, 138 `auto` i1, 140 `csys` i4 |
| 1024 | adim | 136 | 40 `at` f8×3, 64 `r` f8, 72 `a1` f8, 80 `r1` f8, 88 `a2` f8, 96 `r2` f8, 104 `tdir` f8, 112 `arrow` f8, 120 `size` f8, 128 `digits` s2, 130 `auto` i1, 132 `csys` i4 |
| 4096 | group | 68 | 40 `name` chars×21, 62 `n` s2, 64 `members` i4 |
| 8192 | csys | 184 | 40 `name` chars×11, 52 `mat` f8×16, 180 `csys` i4 |
| 16384 | part | 80 | 40 `name` chars×21, 62 `old` s2, 64 `dsize` s2, 68 `data` i4, 72 `idtab` i4, 76 `nid` s2 |
| 32768 | bplane | 140 | 40 `p1` f8×3, 64 `p2` f8×3, 88 `p3` f8×3, 112 `p4` f8×3, 136 `csys` i4 |

What they mean, all **C** unless marked:

- **line, arc, curve:** `font` is 0 solid, 1 dashed, 2 dash-dot. `dash` is the length of a dash. A gap is a quarter of it.
- **point:** drawn as a small cross of a fixed size on the screen.
- **arc:** centre, radius, start and end angle, counterclockwise. The end is never below the start: where the typed end was, 360 is taken off the start, so 120 to 30 is stored as -240 to 30 and 300 to 60 as -60 to 60. **C** If `nseg` is 0, that's the whole truth and z is 0. **If `nseg` isn't 0, ignore x, y and the angles** and draw the segments: the arc is in a turned system. In 3D jobs the two agree when the plane is the basic one.
- **curve:** `seg` is the exact chain of `nseg` segments. `graph` is a second one for drawing, used for curves on surfaces. If they point to the same place, there's only one. `plane` points to a 4 × 4 matrix for flat curves.
- **text:** left end of the base line. A character takes `height` × `width` / 60, so width 60 makes them as wide as they are high. `slant` 15 is the normal lean, in degrees. `str` points to `n` bytes: the characters and a 0 byte, which `n` counts. An empty text has `n` = 1. **C** `font` is the number of a font file outside the job.
- **hatch:** all lines are ready, already cut off at the edges and at holes: `lines` points to chained pages with 4 × f8 for each line, x1 y1 x2 y2. The edges aren't kept. They're only in the program.
- **ldim** (length) and **cdim** (diameter): the two measured points, the place of the text, and `way` 0 horizontal, 1 vertical, 2 parallel. The measured number isn't kept. Work it out, with `digits` decimals. A diameter has the sign for it in front. `auto` 0 leaves the number out.
- **rdim:** p1 the tip of the arrow, p2 the bend, p3 the end of the line, `r` the radius, with an R in front.
- **adim:** centre, radius of the arc, the two angles, `r1` and `r2` where the extension lines begin, `tdir` the direction of the text. With lines at 0 and 41.63 degrees that start at the corner, and the dimension typed inside their angle, alternative 1 stored 180 and 221.63: the opposite angle. The screen has the number inside the typed angle and draws the arc the long way round. **C** (`dim_angle`)
- For all of them, `arrow` is the length of the arrow, and it's 2/5 as wide. `size` is the height of the text. **The z values of dimensions in flat drawings are junk**, even NaN.
- **group:** a name and a list of i4 addresses. A group can hold groups, and a shape can be in many.
- **csys:** a name of up to 10 letters and a matrix. Row by row: the unit axes of the system in the basic one, and in the 4th column minus the origin's share along that axis. So it takes a point from basic to local, and the origin is -(row1 × m14 + row2 × m24 + row3 × m34). Drawn as arrows of a fixed size on the screen.
- **bplane:** four corners, a flat face for hiding and shading. The third may be equal to the second for a triangle.
- **transform:** a matrix, not drawn.

Drawing a length dimension takes a few rules: which side the arrows are on, whether the line runs on under the text, and which way the text faces. `straight_dim`, `radius_dim` and `angle_dim` in `varkon.py` do it, and they match the screen to the pixel in `dims` and `dimset`. They follow the freed source, `gp9.c`, `gp15.c`, `gp18.c` and `gp19.c`. **F C**

### Segments

| offset | field | type |
|---|---|---|
| 0 | `c0` | f8 × 4 |
| 32 | `c1` | f8 × 4 |
| 64 | `c2` | f8 × 4 |
| 96 | `c3` | f8 × 4 |
| 128 | `next` | i4 |
| 132 | `offset` | f8 |
| 140 | `length` | f8 |
| 148 | `kind` | s2 |
| 150 | `sub` | s2 |
| 152 | `surf` | i4 |
| 156 | `surf2` | i4 |

160 bytes.

`c0` to `c3` are each x, y, z, w. For t from 0 to 1, P(t) = c0 + c1 t + c2 t² + c3 t³, and the point is x/w, y/w, z/w. Splines have w = 1. Conics and circles use it. **C**

`next` is the address of the next segment, 0 at the end. `offset` isn't 0 for an offset curve: move the point by that much, square to the curve in its plane, to the right for a positive one. The curve underneath stays exact. **C** `length` is the arc length. `kind` 2 is a curve in the u and v of a surface, which `surf` points to: then x and y are u and v. **R** `sub` and `surf2` are for curves between two surfaces. **F**

### Parts

`data` points to the part's call:

| offset | field | type |
|---|---|---|
| 0 | `type` | s2 |
| 2 | `attr` | s2 |
| 4 | `csys` | i4 |
| 8 | `npar` | s2 |
| 12 | `types` | i4 |
| 16 | `values` | i4 |
| 20 | `vsize` | s2 |
| 24 | `attrs` | i4 |
| 28 | `asize` | s2 |

32 bytes.

- `csys` is the system it was placed in. `types` points to 8 bytes for each parameter: a type byte (1 INT, 2 FLOAT, 3 STRING, 4 VECTOR, 5 REF), three of junk, and an i4 offset into `values`. The names are only in the library's `.MBO`.
- `attrs` points to pen, level and so on that were given to the call.
- `idtab` in the part's record is an ID table of `nid` entries, like the main one. So objects are numbered within a part, and `#2#3#5.1` is object 5.1 of part 3 of part 2. Parts in parts work the same way. **C**

### Long data

Hatch lines, loft patches and lists of 1024 bytes or more have pages of their own. Each page starts with an i4, the address of the next page or 0, and then 1020 bytes of data. **R**

### Surfaces

A surface is a grid of `nu` × `nv` patches. `table` has their addresses, i4, with v running first: (1,1) (1,2) ... (2,1). `wire` has six chains of segments for showing it: four edges and two middle lines, with `nwire` segments in each. The edges are drawn solid and the middle lines dashed. **C**

**The wires aren't exact.** They were up to 0.12 mm off the surface where the true edge is a spline. Work out the patches if it matters. `ku`, `kv` and `cpts` are an f4 B-spline that comes near the whole surface, for shading: orders, knots, and 3 × f4 for each control point. **R F**

| offset | field | type |
|---|---|---|
| 0 | `kind` | s2 |
| 4 | `data` | i4 |
| 8 | `cptr` | i4 |
| 12 | `su` | s2 |
| 14 | `sv` | s2 |
| 16 | `iu` | s2 |
| 18 | `iv` | s2 |
| 20 | `us` | f8 |
| 28 | `ue` | f8 |
| 36 | `vs` | f8 |
| 44 | `ve` | f8 |
| 52 | `box` | f8 × 6 |
| 100 | `boxflag` | s2 |
| 104 | `cone` | f8 × 4 |
| 136 | `coneflag` | s2 |

140 bytes.

`kind`: 1 cubic, 2 rational cubic, 3 loft, 4 flat facet, 5 shares the data of patch `su`, `sv`. Also 6 to 15 in the source, which we never met. `us` to `ve` is the piece in use, from 1 to 1.99999. `cptr` is junk.

For all kinds u and v run from 0 to 1, then the point is moved by `offset` along the unit vector of ∂u × ∂v. The formulas were checked against the wires. The largest gap was 0.00005 where the wire is exact. **C**

- **Cubic:** x = Σ a[4i + j] uⁱ vʲ for i and j from 0 to 3, and the same for y and z.
- **Rational:** the same with a fourth set, w, and x/w, y/w, z/w. **F**, never met.
- **Facet:** four corners. Two flags say whether it's two triangles and whether it's real. An optional record of 172 bytes has pen, level and so on for that facet.

| offset | field | type |
|---|---|---|
| 0 | `x` | f8 × 16 |
| 128 | `y` | f8 × 16 |
| 256 | `z` | f8 × 16 |
| 384 | `offset` | f8 |

392 bytes.

| offset | field | type |
|---|---|---|
| 0 | `p1` | f8 × 3 |
| 24 | `p2` | f8 × 3 |
| 48 | `p3` | f8 × 3 |
| 72 | `p4` | f8 × 3 |
| 96 | `uv` | f8 × 8 |
| 160 | `triangles` | i4 |
| 164 | `defined` | i4 |
| 168 | `attrs` | i4 |

172 bytes.

**Loft**, in chained pages:

| offset | field | type |
|---|---|---|
| 1120 | `flag` | s2 |
| 1332 | `offset` | f8 |
| 0 | `spine` | segment, 160 bytes |
| 160 | `lim1` | segment, 160 bytes |
| 320 | `lim2` | segment, 160 bytes |
| 480 | `tan1` | segment, 160 bytes |
| 640 | `tan2` | segment, 160 bytes |
| 800 | `mid` | segment, 160 bytes |
| 960 | `pval` | segment, 160 bytes |
| 1124 | `vs` | line, 104 bytes |
| 1228 | `ve` | line, 104 bytes |

1340 bytes.

`flag` says how it's made. `spine`, `lim1` and so on are segments with their full 160 bytes.

| `flag` | From | Point at u, v |
|---|---|---|
| 4, ruled and cylinder | `lim1`, `lim2` | (1 - v) lim1(u) + v lim2(u'), where u' is at the same share of the arc length of `lim2` as u is of `lim1` |
| 3, turned | `spine`: the axis. `lim1`, `lim2`: first and last place of the curve | lim1(u) turned about the axis by v times the angle between the two |
| 5, swept | `spine`: the path. `lim1`: the section. `pval`: a fixed direction in its c0 | spine(u) + X x + Y y + Z z with (x, y, z) = lim1(v), Z the tangent of the spine, X = fixed direction × Z, Y = Z × X |
| 1, conic with p | all but `mid` | below |
| 2, conic through a curve | all but `pval` | below |

For a conic, cut everything with the plane square to the spine at u. It gives A on `lim1`, B on `lim2`, and the tangent points on `tan1` and `tan2`. T is where the line from A to its tangent point meets the one from B to its own. With p = y of `pval`(u):

point = ((1-p)(1-v)² A + 2p v(1-v) T + (1-p) v² B) / ((1-p)(1-v)² + 2p v(1-v) + (1-p) v²)

For flag 2, p is the one that makes the curve go through `mid`. **F** for that, **C** for flags 1, 3, 4, 5. For flag 1 the gap to the wires was up to 0.08 on the long edges and 0.02 to 0.04 on the others, and we didn't find out how much of that is the wires' fault.

Values that aren't set are -0.123456789 and -12345.

**There are no surfaces trimmed by curves.** `sur_trim` only cuts out a rectangle in u and v, and makes new patches for it. **C**

## Drafting mode: what editing does

`.RIT` has the layout of `.RES`. **C** (`draft_*`)

- Move and rotate change the shape's coordinates where it is. Its number stays.
- Copy and mirror add **a part**, named `COPY` or `MIRROR`, that holds the new shapes. The first shape stays. Two copies made in one go are two lines in one part. A reader that skips parts loses them.
- Delete puts -2 in the ID table.
- The module name inside stays that of the job as first saved, also when the files are renamed.

## `.MBO`

i4: the size of the rest. Then a tree of small records. **Pointers count from byte 4.** 0 is no pointer. **To recognise one:** the i4 is the file size - 4, and byte 4 is 1. **R**

The module, at byte 4:

| offset | field | type |
|---|---|---|
| 0 | `cls` | i1 |
| 4 | `name` | i4 |
| 8 | `type` | i1 |
| 9 | `attr` | i1 |
| 12 | `system` | i4 |
| 16 | `pars` | i4 |
| 20 | `symbols` | i4 |
| 24 | `statements` | i4 |
| 28 | `idmax` | s2 |
| 32 | `datasize` | i4 |

36 bytes.

`type` is 2 drawing (flat) or 3 geometry (3D). `attr` is 1 local, 2 global, 3 basic, 4 macro. The system block follows at 36. `idmax` is the highest number used.

**Lists** are used for everything. The list: class 8, first item, last item (12 bytes). An item: class 6, value, next item (12 bytes).

**Symbols** hold name, two links of a search tree, next symbol (4 × i4), and a kind byte at 16: 1 variable, 2 constant, 3 label, 6 module. From 20 on a variable has type, address, class (1 local, 2 parameter), default value. A constant has type and value. The first symbol is the module.

**Types:** a negative number is built in: FLOAT -3560, INT -3544, VECTOR -3576, REF -3592, STRING -3624. Others point to a record: size i4, kind byte, pointer. Kind 3 is a string of size - 1. Kind 8 is an array: low s2, high s2, type of the elements.

**Parameters:** class 2, symbol, default, prompt (each i4, from byte 4).

**Attributes** (`PEN=2`): class 5, a number from 1 to 25 in the order of the table under `.JOB`, and the value at 4.

**Expressions** are class 4 with a kind at byte 1:

| Kind | From byte 4 |
|---|---|
| 1 two operands | left, right, operator byte |
| 2 one operand | operand, operator byte |
| 3 constant | type byte, then from 8: 1 i4, 2 f8, 3 pointer to text, 4 pointer to 3 f8, 5 a chain of seq s2, ord s2, next |
| 4 variable | symbol |
| 5 array element | symbol, list of indices |
| 6 part of a vector | expression, 1 x, 2 y, 3 z |
| 7 function | its number, list of arguments |

Operators: 1 >, 2 >=, 3 =, 4 <>, 5 <, 6 <=, 7 NOT, 8 AND, 9 OR, 10 +, 11 -, 12 /, 13 *, 14 **.

**Statements** are class 3 with a kind at byte 1:

| Kind | From byte 4 |
|---|---|
| 1 := | left, right |
| 2 if | list of (class, condition, statements), else |
| 3 for | variable, from, to, step, statements |
| 4 goto | label |
| 5 procedure | its number, list of arguments |
| 6 part | object number s2, then from 8: name, its arguments, arguments of `part`, attributes |
| 7 shape | object number s2, then from 8: number of the routine, arguments, attributes |
| 8 empty | |
| 9 label | label, statement |

**Built-in routines have negative numbers.** They're addresses in the program's own table, so another version will have others. We learnt these by compiling one small program for each: `poi_free` -8, `poi_proj` -64, `lin_free` -120, `lin_proj` -176, `lin_ang` -232, `lin_offs` -280, `lin_tan1` -336, `lin_tan2` -392, `arc_1pos` -448, `arc_2pos` -504, `arc_3pos` -560, `arc_offs` -616, `arc_fil` -672, `xhatch` -880, `text` -976, `csys_3p` -1024, `group` -1072, `ldim` -1120, `cdim` -1168, `rdim` -1216, `adim` -1264, `arccos` -1312, `arcsin` -1360, `arctan` -1408, `cos` -1456, `sin` -1504, `tan` -1552, `ln` -1600, `log` -1648, `sqrt` -1696, `abs` -1744, `frac` -1792, `round` -1840, `trunc` -1888, `arcl` -1936, `intersect` -1984, `on` -2040, `vec` -2088, `mode_local` -2328, `mode_global` -2384, `set` -2440, `ascii` -2488, `str` -2536, `chr` -2584, `val` -2632, `length` -2680, `substr` -2728, `tang` -3752, `centre` -3800, `symb` -5024, `del` -5120, `blank` -5224, `unblank` -5272, `blank_lev` -5464, `unblank_lev` -5520, `act_lev` -5624, `act_view` -5840, `lst_exi` -6472, `lst_lin` -6520, `act_vnam` -6624, `act_pen` -6680, `act_scl` -6728, `act_jobnam` -7168, `act_tsize` -7728, `cur_comp` -8120, `finds` -8232, `vecl` -8280, `vecn` -8328, `vprod` -8872, `lin_perp` -8920, `b_plane` -9680, `csys_1p` -9776, `exit` -10248, `exestat` -10296, `set_basic` -10440, `cur_conic` -10496, `cur_spline` -10608, `cur_offs` -10664, `inv_on` -10720, `cur_trim` -10768, `curv` -10880, `inv_arcl` -10984, `n_intersect` -11200, `sur_exdef` -11368, `cur_sil` -11424, `cur_int` -11472, `cur_iso` -11520, `norm` -11568, `tform_move` -11616, `tform_rotl` -11728, `tform_mirr` -11784, `tform_usrdef` -11896, `tcopy` -11952, `sur_conic` -12848, `sur_offs` -12904, `mode_basic` -13272, `sur_splarr` -13328, `sur_approx` -13440, `sur_comp` -13496, `sur_trim` -13552, `cur_splarr` -13752, `cur_conarr` -13808, `cur_approx` -13976, `random` -14416, `sur_rot` -15736, `endp` -15840, `startp` -15888, `sur_usrdef` -16544, `sur_cyl` -16600, `sur_sweep` -16704, `sur_ruled` -16760.

**Statements that were deleted by hand stay in the file.** The list just goes round them. `varkon.py` finds and prints them. **C** Constants that the compiler turned from whole numbers into fractions leave dead records too. **C**

## `.JOB`

No recognition mark, but the system block comes first. 7101 bytes and 306 more for each window. The parts follow each other **without padding**, except inside records.

| At | What |
|---|---|
| 0 | system block |
| 68 | kind of module s2, its attribute s2, i4, i4 (junk, a pointer in memory) |
| 80 | matrix of the active coordinate system, 16 × f8. Zeros for the basic one |
| 208 (`0xd0`) | current attributes, 140 bytes, below |
| 348 (`0x15c`) | 2000 bytes, one for each level: 1 is hidden |
| 2348 (`0x92c`) | 100 level names of 14 bytes: level s2, name of up to 10 letters and a 0, one of padding |
| 3748 (`0xea4`) | the active view, 156 bytes, below |
| 3904 (`0xf40`) | 20 stored views of 156 bytes. An empty name ends the used ones |
| 7024 (`0x1b70`) | name of the active system, 11 bytes |
| 7035 | grid: x, y of its origin, dx, dy, 4 × f8 |
| 7067 | grid shown, i4 |
| 7071 | curve accuracy f8, scale of the drawing f8 |
| 7087 | menu shown s2, status line s2, way to give positions s2 |
| 7093 | address of the active system in `.RES`, i4 |
| 7097 | number of windows, i4 |
| 7101 | the windows |

| offset | field | type |
|---|---|---|
| 0 | `pen` | i4 |
| 4 | `level` | i4 |
| 8 | `lfont` | i4 |
| 12 | `afont` | i4 |
| 16 | `ldashl` | f8 |
| 24 | `adashl` | f8 |
| 32 | `tsize` | f8 |
| 40 | `twidth` | f8 |
| 48 | `tslant` | f8 |
| 56 | `dtsize` | f8 |
| 64 | `dasize` | f8 |
| 72 | `dndig` | i4 |
| 76 | `dauto` | i4 |
| 80 | `xfont` | i4 |
| 84 | `xdashl` | f8 |
| 92 | `blank` | i4 |
| 96 | `hit` | i4 |
| 100 | `save` | i4 |
| 104 | `cfont` | i4 |
| 108 | `cdashl` | f8 |
| 116 | `tfont` | i4 |
| 120 | `sfont` | i4 |
| 124 | `sdashl` | f8 |
| 132 | `nulines` | i4 |
| 136 | `nvlines` | i4 |

140 bytes.

| offset | field | type |
|---|---|---|
| 0 | `name` | chars × 16 |
| 16 | `is3d` | i1 |
| 17 | `bydir` | i1 |
| 20 | `dir` | f8 × 3 |
| 44 | `mat` | f8 × 9 |
| 116 | `dist` | f8 |
| 124 | `win` | f8 × 4 |

156 bytes.

- `dir` is the direction that you look **from**: (0, 0, 1) is from above, (1, 1, 1) is iso. The window is xmin, ymin, xmax, ymax on the screen's axes, in the drawing's lengths.
- From direction (x, y, z) the screen's right is (z, 0, -x), and up is square to both. Looking straight along Y, right is Z and up is X. **F C**
- `dist` is for perspective, 0 without. **S** The distance given in a second window **wasn't saved** at all. **C**

A window has x, y, width, height (s2), a view name of 16 letters, **xmin, xmax, ymin, ymax**, which is another order than in the view, and 250 bytes of bits, one for each level: 1 is shown. A second window reopened further to the right than it was. **C**

## `.PLT`

A GKS metafile in text: a header with `GKSM`, the program's name, date and number formats, then items with a number, a length and a text. We saw items 1 (page), 175 and 173 (window), 11 (polyline) and 0 (end). The year is written as 19126 for 2026, and 19127 for 2027. A dashed or dash-dot line is written as its separate strokes. The pen is in item 173. **C** Text is drawn as lines. The program can read it back as a part. **C**

## DXF

- **2D export:** only an ENTITIES section. LINE, CIRCLE and ARC stay what they are. Texts, dimensions and hatches become POLYLINEs. The layer is `LAY` and the level, colour (62) is the pen. A dashed line has the line type (6) `DSH3`, a dash-dot one `CEN3`. A conic curve becomes a POLYLINE. **C**
- **3D export:** only `b_plane`s, each as a 3DFACE on layer 0. Lines, curves and surfaces are silently left out. **C**
- **Import** makes one part, `dxf_2D("name", position, size, angle)`. The job reads the DXF again each time it runs, so keep the file. A polyline comes back as single lines. **C**

## Not worked out

- What `crypt`, `mpcode`, `global_ref` and the record versions mean.
- The character set from 128 to 159, and what font numbers above 1 look like.
- Rational patches, patch kinds 6 to 15, conics with a middle curve, light and material. The program never wrote one for us, or we didn't try.
- What a protected job looks like. We left that menu alone.
- About a dozen built-in routines that the freed source has and we didn't compile.
- How the program chooses its number of steps for an arc on the screen.
- Files of other versions, or from machines with the bytes the other way round.
