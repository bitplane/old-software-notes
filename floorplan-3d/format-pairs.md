# FloorPlan 3D 7: what pairs of plans show in the file

The plans are in `tests/data/floorplan-3d/fine` of oldcad, except those with the maker's own models in them.

Offsets count from the start of the decompressed body unless a record is named.

- **Wall finish.** In the new instance records, the RGB bytes begin 9 bytes after the last character of Exterior. The default bytes are **be 95 67** and the custom bytes are **11 5d c9**. The u32 starting 13 bytes after the label is 1 for Brick and 2 for Scored Split. The catalog definition still carries its original finish, so the placed wall's finish also matters.
- **Dimensions.** The two decompressed bodies differ only at byte **0x3b9**, which is 1 when dimensions display and 0 when hidden. The display checkbox round-trips. Separate changes to rounding, spacing, offset, text location, arrows, extension lines and opening-dimension enable produced byte-identical BMF saves.
- **Roof openings.** Both added objects occur inside the parent roof record of sort 2, family 6. In these files the placed skylight starts at roof + **0x1e6** with sort 7, family 6. The dormer uses sort 5, family 6 at the same relative position. Two f64 values at opening + **0x32** and **0x3a** are consistent with distances along and up the sloping face. The model reference at opening + **0x4a** has family 70, with sort 6 for the skylight and sort 4 for the dormer.
- **Lot and terrain.** The lot type repeats edge lengths and setbacks as f64 values. The custom closing-edge setback appears at **0x7e8**, **0x828** and **0x840**. The placed hill follows the lot in the site data, with sort 2, family 29. Three f64 placement coordinates begin 50 bytes into that terrain record.
- **Gates.** One fence segment of sort 2, family 32 becomes three when a gate is inserted. The middle segment has a gate type reference of sort 4, family 98. The left-gate plan carries both types. Follow the placed reference to determine handedness.
- **Lamps.** The placed lamp starts at **0x25920** in this group. Watts are a u32 at lamp + **0x138**, the distribution flag is a byte at **0x140** (0 Point, 1 Spot), and lumens are an f64 at **0x144**. The u32 beam and field angles in degrees are at **0x14c** and **0x150**. Four white-filter bytes **ff ff ff 00** follow.
- **Camera lens.** The lens angle in degrees is an f64 at body offsets **0x379** and **0x7c9** for the active and named views in this pair. The camera height at **0x3c9** and **0x819** is 5657 in both.
- **Imported box.** Angle in degrees is the f64 at **0xafb**. Position follows at **0xb03** as three f64 values. Raising the box changes both the placed z and a preceding distance-off-floor value to 700.
