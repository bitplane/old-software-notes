# The `.asm` file of freeCAD 1 (September 2000)

This is the program by Aik-Siong Koh, 32-bit Windows, written in Smalltalk. **It isn't today's FreeCAD**, and its files have nothing to do with `.FCStd`. `.asm` is also the usual ending of program source for assemblers, so go by the first bytes.

Marks: **checked** = our own drawings show it, named in brackets. *Seen* = it's so in the files, but we didn't change it on purpose. *Guess* = the most likely meaning.

`freecad1.py`, beside these notes, reads all of this. It reads the files of both of our test sets and the maker's 10 samples to the last byte and finds nothing unknown in them (the samples with the first version of the reader). It complains about any class, variable, message or leftover object that it hasn't met before. Its picture lies on the program's own for all our drawings but the two unfinished sketches, which the program doesn't show, within 2 screen dots, and also for all 20 steps of a moving one.

## Where the program is from

`freecad1.zip`, 4,246,609 bytes, sha256 `72a86bddf51951ae51dae3da338a4576fd31c32decfd01f524ffbb34b0da0588`, in [CICA 32 for Windows, January 2001, disc 3](https://discmaster.textfiles.com/browse/10268), folder `disc4/cad`. It has `freeCAD1.exe` (the Smalltalk engine, 1998), `freeCAD1.im` (the program, 11 September 2000), a readme and ten samples. The maker's site has later ones: [version 9 for Windows and 8.4 for Linux and Mac OS 9](http://ar-cad.com/freecad/download.html). We haven't tried them or seen their files.

## The stream

The file is a plain stream of Smalltalk objects, as VisualWorks writes them with its "BOSS" (Binary Object Streaming Service). Nothing in it is packed. Low byte first. *The name BOSS and the number 7 are in the file. The rest was worked out from the files.*

| Place | Size | What |
|---|---|---|
| 0 | 7 | `BOSS 7 ` with the space |
| 7 | 2 | 1 |
| 9 | 4 | 14, the number of classes that count as known |
| 13 | 4 | the root, a reference with 4 bytes (see below). It's the assembly |
| 17 | 4 | n, the number of objects |
| 21 | 4 | size of all the bodies together |
| 25 | 4 × n | the table, one entry for each object |
| 25 + 4n | | the bodies, one after the other, without gaps, to the end of the file |

**A table entry** has a kind (1 byte), a length (1 byte) and Smalltalk's identity number for the object (2 bytes, below 16384). The identity number isn't needed. In two drawings made after separate restarts, `RECT` and `RECTZ`, it was the same for all 582 objects, so it says nothing about the user or the time.

The length is that of the body in bytes. 255 means that the real length is a 4-byte number in front of the body.

| Kind | Meaning |
|---|---|
| low four bits 0 | the class is written in front of the body, as a reference |
| low four bits 1 to 15 | the class is the 1st to 15th in the list of recent classes |
| 0x10 | never seen |
| 0x20 | the body is raw bytes. Otherwise it's a row of references |
| 0x40 | the class in front isn't put in the list |
| 0x80 | references have 2 bytes. Otherwise 4 |

**The list of recent classes** has 15 places. At the start it holds the 14 known classes. A class that is written out goes to the front and the last one drops out. Using one from the list doesn't move it. Order in front of the body: class, then long length, then body.

Of the known classes we met 1 Symbol, 4 "send a message", 5 Double (8 bytes) and 8 Class. The other ten never turned up.

**A reference**, by its lowest two bits:

| Bits | Meaning |
|---|---|
| 2 | object number v >> 2, counted from 0 |
| 3 | a whole number, v >> 2, with a sign. As a class, 0x23 = 8 = Class |
| 0 | 0 nothing, 4 true, 8 false. Above that, object number (v >> 2) - 3 |
| 1 | a single character *(guess, never seen)* |

The last kind is used for object numbers that don't fit in 2 bytes, and for the root.

**A class** is an object too, with 5 values: its name, false, a version text or nothing, a whole number, and the list of its variables' names. The low 7 bits of the whole number say how many variables there are. 0x1000 says that numbered items follow them. So the file explains itself: an object of a class is its variables in that order, then its items.

**A message** (known class 4) has three values, receiver, name and arguments, and stands for its answer. Only two turned up. `IdentitySet withAll:` followed by the members is a set, and `IdentityDictionary withKeysAndValues:` followed by key, value, key, value is a dictionary.

**Lists.** `OrderedCollection` has `firstIndex` and `lastIndex`, counted from 1, and only the items between them count. `Array` and the `StM...` columns, rows and matrices are plain lists. A matrix is a list of rows.

**Extras.** Many objects have an `eventTable`, a dictionary. That's where the name is, and everything that not every object has. A value there can be wrapped in a `MessageSend` with the selector `yourself`; the receiver is the value.

## What the objects mean

Lengths are in metres, angles in radians, masses in kg, times in seconds, forces in newtons. **Checked** by typing: the dialogs name these units, except that they take degrees. A stiffness of 30 Nm for each degree is 1718.87 in the file (`TSPRING`). There's no other unit in the program, and the file doesn't name any. It has an object `MbDUnits` in which every value is 1.

All numbers are 8-byte reals, and text is one byte for each letter, in **Windows code page 1252**. **Checked** (`ACCENT`: ü is FC, € is 80). Letters outside that code page don't survive typing: Ω was stored as `O` and Ж as `?` (a probe, under Wine, not in the test set). Names of 127 letters are stored whole (`LONGNAME`).

### Places

`GEOCartesianFrame2` says where a thing is and how it's turned:

| Variable | Meaning |
|---|---|
| `refFrame` | the frame that it's measured from. Nothing for the assembly's own |
| `rFfF` | its origin there |
| `aAFf` | its turn, a 3 × 3 matrix in three rows. A point p of the thing is at `rFfF` + `aAFf` · p |
| `dependentFrames`, `body` | the frames that hang on it, and the thing that it belongs to |
| `rOfO`, `aAOf` | always nothing |

**Checked** (`MOVED`, `MARKERS`). So it's a matrix, not angles or a quaternion. Turns typed as angles are about x, then y, then z, each about the axes as already turned: 10, 20, 30 gives Rx · Ry · Rz. The angles aren't kept.

### The assembly

`GEOAssembly` is the root. It has `refFrame`, `markers`, `anyParts` and `constraintSets` (joints and motors). In its extras: `getName`, `getForcesTorques`, `getGravity`, `getTime`, and after a simulation `getSimulationData`, `getInputData`, `getTimeSeries`, `getDataSeries`, and `getAnimationData` once the film has been played.

### A part

`GEOPart` has a frame, markers, `featureOrder` (how it was made) and `solidModel` (the finished solid). In its extras: `getName`, `getMassMarker`, and after a simulation `getInputData` and `getDataSeries`. The frame's extras have `getvOfO` and `getomeOfO`, the starting speed and turning speed, along the world's axes (`VELOCITY`).

**How it was made.** `GEOFeatureOrder` has a list of `features`. In every file the list has at most one. Two rectangles in one sketch can be drawn and saved (`RESKETCH`), but giving them a height fails.


- `GEOExtrudedFeature`: `sketch`, `zStart`, `zEnd`, and `isCut`, which is always false. There's no way to cut in the menus.
- `GEONotDoneFeature`: its `feature` is a `GEOSketchedFeature` with only a sketch. The outline has no height yet (`RECTSK`).

`GEOSketch` has a frame and `graphics`, which is a set (the `IdentitySet withAll:` message below), also when there's one shape in it. The three planes are three frames (`RECT`, `PLANEXZ`, `PLANEYZ`). In the graphics:

- `GEORectangle`: `xLength`, `yLength`. The frame is the lower left corner, turned by the angle typed (`RECTROT`)
- `GEOEllipse`: `xRadius`, `yRadius`, the frame is the centre. **A circle is stored as an ellipse** with two equal radii (`CIRCLE`), though the program's own screen says "Circle" while you draw it

**The finished solid** is in the file too, so a reader never has to work anything out. `GEOSolidModel`:

| Variable | Meaning |
|---|---|
| `vertexs` | corners, `GEOWEVertex` with `point` in the part's coordinates |
| `edges` | `GEOWingedEdge` with `vertex1`, `vertex2`, the faces on both sides, `face12` and `face21`, and up to four neighbouring edges |
| `faces` | `GEOWEFace` with `polyline`, a closed outline with the first point again at the end, flat in a frame of its own |
| `boundingBox` | two corners |
| `momentsOfVolume` | volume `m1`, first and second moments, centre `rPcP`, main moments `aJpp` and their axes `aAPp` |

**Checked** with the numbers typed: 8 corners for a box, 32 for a cylinder. A circle becomes 16 flat sides and its volume is that of the 16-sided shape, 2.6% less than a real cylinder's. So its mass is off by the same amount. Along the lower edges some of the neighbours are missing, so don't rely on them.

Drawing in a finished sketch again removes the solid and turns the feature back into one that isn't done (`RESKETCH`). The mass stays behind with its old numbers.

### Mass

`GEOMassMarker` has `mass`, `aJppx`, `aJppy`, `aJppz`, `density` and a frame at the centre of mass, along the main axes (`DENSITY`). The masses are those of the solid times the density. If you type your own (`USERMASS`), the old density stays in the file, so it doesn't say which way was chosen. Compare mass with density × volume. There are no materials.

### Markers

A joint never holds on to a solid. It holds two `GEOMarker`s, little axes that sit on a part or on the assembly. `refFrame` is the place in the part. `guideFrame` is the frame of the face that it was put on, which the dialog measures from (`MARKERS`).

### Joints and motors

All have `markerI`, `markerJ` and `constraints` (always nothing). They hang in `constraintSets`.

| Class | Lets free | File |
|---|---|---|
| `GEORevoluteJoint` | turning about z | `JREV` |
| `GEOCylindricalJoint` | turning about z and sliding along z | `JCYL` |
| `GEOTranslationalJoint` | sliding along z | `JTRA` |
| `GEOSphericalJoint` | all turning | `JSPH` |
| `GEOUniversalJoint` | turning about two axes | `JUNI` |
| `GEOPlanarJoint` | sliding in the xy plane and turning about z | `JPLA` |
| `GEOFixedJoint` | nothing | `JFIX` |
| `GEOKineIJ` | everything. It only measures from I to J | `KINIJ` |
| `GEORotationalMotion` | the turn about z is given: `phiIJ` is a function of time | `TREADLE1` |
| `GEOTranslationalMotion` | the place along z is given: `zIJ` is a function of time | `MTRANS` |

The kinds are **checked**. What each lets free is from the program's own help; we tried the revolute and the cylindrical one with a motor.

Both motions have six places, `xIJ`, `yIJ`, `zIJ`, `phiIJ`, `theIJ` and `psiIJ`, and only one is filled. A motor is an object of its own on the same two markers as its joint.

**A function isn't text.** It's a small tree: `StMPolynomial` with `coeffs`, constant first, of `GEOTime`. The dialogs only ask for a constant and a slope, so it's always a + b·t. After a simulation, the time in it points on to a few more function objects (`StMProduct`, `StMCompositeFunctionX`, and `StMSum` in one sample) that belong to the solver. a and b stay in `coeffs`.

### Forces

They hang in `getForcesTorques`, also between two markers.

| Class | Values | File |
|---|---|---|
| `GEOSpringDamperForce` | pull = `setForce` + `stiffness` · (length - `setLength`) + `damping` · speed | `FSPRING` |
| `GEOSpringDamperTorque` | the same with `setTorque` and `setAngle` | `TSPRING` |
| `GEOGeneralForce` | `aFIeKe`, three functions of time. Only the third, along z, can be typed | `FGENERAL` |
| `GEOGeneralTorque` | `aTIeKe`, the same | `TGENERAL` |
| `GEOGravity` | `gXYZ` | `GRAVITY` |

**Checked:** in `SPRINGY`, this formula with the saved places and speeds gives the saved force at all 11 times, to 0.001%. In `TWIST` the torque of 12.5 - 3·t is 9.5 after one second.

A new assembly has no gravity in the file. The first simulation puts in 0, -9.81, 0 (`TREADLE1` and `TREADLE2`). **There are no contacts**: parts pass through each other.

### The saved motion

**Checked:** it's complete, and playing it needs no sums. We drew all 20 steps of `TREADLE2` from the file, and each lay on the program's picture.

- **Times.** `getTimeSeries` of the assembly is an `Interval` with `start`, `stop` and `step`. `stop` is a tenth of a step after the end, so that the last time isn't lost to rounding.
- **Parts.** `getDataSeries` of **each part** is a list with one `GEOPosVelAccData` for each time: place `rOfO`, turn `aAOf` (a matrix again), speed `vOfO`, turning speed `omeOfO`, and both accelerations, `aOfO` and `alpOfO`. All of them are for the part's own origin, along the world's axes. The assembly has such a list too, all zeros.
- **Joints, motors and forces** have a list of `GEOForceTorqueData`: `aFIO` and `aTIO`, the force and torque on marker I, along the world's axes. In `SETTLED` the joint on the ground carries -36.79 N, the weight of the hanging block.
- `getInputData` is the state before the simulation. The program can go back to it.
- `getSimulationData` has what was typed: start, end, output step, smallest and largest step, tolerances.
- `getAnimationData`: number of pictures, current, first and last, direction, pictures a second.

The frames of the parts hold the place that was on the screen when it was saved: the last one after a simulation, or the picture at which the film was stopped (`PLAYED`).

After a quasi-static run the numbers don't quite match: `SETTLED` has three times and two results. Go by the results.

Nearly half of a kilobyte goes to each part for each time: `TREADLE1` has 31,868 bytes and `TREADLE2`, with 21 times, 79,358.

## Found with the second set (January 2027)

- **The volume has a sign.** `m1` is negative when the extrusion ends below where it starts (`ZDOWN`, `ZREV`) or when a length of the rectangle is negative (`RECTMIRR`). The typed numbers are stored as typed, so take the smaller and larger yourself. With a density the mass is negative too: `ZDOWNDENS` has -375 kg.
- **Very small and very large** numbers are stored as typed (`TINY`, 0.001 by 0.002 by 0.0005; `BIG`, 300 by 150 by 100).
- **Directions** typed as a z axis and a vector in the xz plane become the same matrix: z along the first, x the part of the vector at right angles to it, y = z × x (`DIRPOS`, `MASSROT`).
- **Starting speed** (`getvOfO`) is that of the part's own origin, not of its centre of mass, and `getomeOfO` is along the world's axes. **Checked** (`FREEFALL`): the centre of mass follows c + v·t + g·t²/2 with v = vOfO + ω × c to within 2e-10 m over 1 s.
- **Animation settings** (`GEOAnimationData`, `ANIM`): `istart` and `iend` are the Start and End pictures counted from 1, `framesPerSecond` the Speed field, `isForward` false for Backward, `icurrent` the picture shown.
- **A motor's constant and slope** can both be negative or zero; `coeffs` keeps both (`MROTNEG`, `MROT30`).

## Leftovers and private things

We looked for them with care: every text in our files and in the ten samples, and every object that the assembly doesn't lead to.

- **Nothing private.** The only texts are the names of the objects, the names of classes and variables, and "Release 4.1", the version of a part of VisualWorks. No user, computer, path, file name, date or program version.
- **No leftovers.** Every object is reached from the assembly. A part or joint that was cut isn't in the file, and neither is what Undo could bring back (`CUTPART`, `CUTJOINT`, `CUTUNDO`). The assembly that was open before isn't there either.
- **Names are the user's.** The program offers `Assembly1Part1` and so on, and anything can be typed instead.
- The view, the zoom and the selection aren't saved.

## Not worked out

- The order of parts, markers and joints in their sets is not the order they were made in (`MARKMANY`): go by the names.

- Ten of the 14 known classes, and characters. They'd stop the reader with a message.
- `getMbDObject` of the gravity, the solver's own copy of it. `getDiscontinuities` and `getTimesAtDiscontinuities`, always empty lists.
- How the four neighbours of an edge are chosen.
- The `.prt` files for single parts that the program's inside mentions. No menu writes them.

## The other file

Simulation > Plot can write a table: `.txt`, with a tab after each value and CR LF after each row, one row for each time, and the names of the curves in the first row (the time comes twice, as X and as the first curve). The plot is of one marker, and `rOfO1`, `rOfO2`, `rOfO3` are its place in the world. **Checked:** five tables agree with the places worked out from the `.asm` to 5e-14. That's the only export. There's no DXF, no VRML and no picture.
