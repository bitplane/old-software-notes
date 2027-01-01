# Stratos PipeCAD .pl: additions from one-change pairs

Settles points left open in [../format.md](../format.md). The files are in [../testdata/fine](../testdata/fine/README.md).
The format is XML text, so places are given as element paths under `PipeLayout`, not byte offsets.

## Where placed things are stored (`floorDatabase/Floor/...`)

| Thing | Path | Fields |
|---|---|---|
| Heater box, condensation trap, external filter, valve | `.../Piperun/pipeDatabase/Pipe/ancillaryDatabase/Ancillary` | `xsi:type` = `HeaterBox`, `CondensationTrap`, `ExternalFilter`, `QuickValve`; `startX/Y/Z`, `id` |
| Power supply unit | `Floor/psuDatabase/PSU` | `startX/Y/Z` only |
| Batteries | `Floor/batteryDatabase/Battery` | `startX/Y/Z` only |
| Display | `Floor/displayDatabase/Display` | `startX/Y/Z`, `partNumber` (1) |
| Expansion housing | `Floor/expansionDatabase/Expansion` | `startX/Y/Z` |
| I/O module | `Floor/relayCardDatabase/RelayCard` | `startX/Y/Z` |
| Virtual detector | `Floor/virtualDetectorDatabase/VirtualDetector` | `startX/Y/Z`, `baseAddress`, `address_1`, `address_2`, `address` |
| Floor label | `Floor/labelDatabase/TextLabel` | `start*`, `end*` (opposite corners), `text`, `showBorder`, `alignment`, `fontSize`, `bold`, `italic`, `underline`, `color` |

`alignment` 0 is left, 1 centred (third choice not tried). `fontSize` takes 8 to 34 in steps of 2. `color` is `#AARRGGBB`.

## Detector

`Detector/isOblique` is the Oblique mode box; `Detector/address` the address (0 shows as an empty box).
Changing the type rewrites `Detector/type`, `options/DetectorType` and `Detector/sensitivity` (0.13 to 0.003 for SOLO).

## English (US) units (`us.pl` against `../testdata/straight.pl`)

`unit` becomes 1 and the numbers themselves are converted, so a reader must apply `unit`:

- feet, 2 decimals: all coordinates, `referenceX/Y`, `pipeType/length` (3 to 9.84), `snapGrid/Area` (100 to 328.08);
- inches, 3 decimals: `innerDiameter` (21 to 0.827), `outerDiameter` (27 to 1.063), `holeSize` (4 to 0.157),
  `minHoleSize`, `maxHoleSize`, `changeHoleSizeBy` and their `options` twins (2 to 0.079, 8 to 0.315, 0.5 to 0.02);
- `sensitivity` 0.13 to 0.04 (per metre to per foot);
- `snapGrid/Granularity` 1 to 0.1; `snapGrid/Units` stays 0; temperature and pressure are unchanged.

Choosing the other unit system closes the project; opening a file of the other system asks whether to convert it.

## Tees and views

A branch drawn from the middle of a pipe does not split that pipe: in `riser.pl` pipe 1 still runs from X=-45 to -10
and pipe 3 starts at X=-30 on it. A reader must find junctions along segments, not only at ends. (`branch.pl`, where the
main pipe is split, had been calculated; that the calculation does the splitting is a guess.) `startY` can be `-0`.
`snapGrid/DefaultView` 1 is front view (0 plan).

## DXF export

- DXF (X, Y, Z) = PipeCAD (X, Z, Y): the 8 m rise in `riser.pl` is a LINE from Z=0 to Z=8.
- Ancillaries are not exported.
- A label is one TEXT at its `start` corner, height (group 40) = `fontSize`, in drawing units (12 m tall in metric);
  colour is ByLayer (62=256), so a red label is not red.
- Detector box: 12 LINEs, colour 1. Pipes: LINEs, colour 1. Endcap: ELLIPSE of radius 0.5, colour 5. All on layer 0.

## The reader

`../read_pipecad.py` reads all 23 files. It reports labels and pipe-mounted ancillaries but not the floor-level
devices (PSU, battery, display, expansion, relay card, virtual detector) or label styles; use `--raw` for those.
It reports `unit` and leaves US numbers in feet and inches, as intended.
