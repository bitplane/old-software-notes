# MetalMan file formats

## Operations files (.MMO)

An MMO stores the recipe for one part: stock, tool definitions, ordered operations and their placement/reference data, plus drawing information and notes. A reader can use the stored resolved operation geometry even if it does not recompute the constraints. The file does not carry the modeler's complete folded face geometry.

[read_mmo.py](read_mmo.py) reads the original binary and emits JSON with stock, notes, tools, operation positions, bend attributes and a record directory. It preserves the order of operation and tool definitions and exposes unresolved reference fields as integers. It checks record framing and the additive checksum. It does not build a full solid or write an MMO.

```sh
python3 read_mmo.py /path/to/SAMPLE5.MMO
```

### Container

All integers and IEEE-754 doubles are little-endian. Each record starts with a `u16 kind` and `u16 size`. Read `size` bytes after those four header bytes. The last two bytes are a `u16` checksum. Sum the preceding body bytes as little-endian unsigned 16-bit words and keep the low 16 bits. The header words and stored checksum are excluded from the sum. The observed stream ends at the last record, with no end marker or trailing bytes.

Sizes in the next table include the checksum. Field offsets below start at the first byte **after** the four-byte record header.

| Kind | Size | Meaning |
| ---: | ---: | --- |
| 0 | 252 | Header. NUL-terminated `MetalMan` at 0 and a version string at 12. This is at absolute offset 16 in the file. |
| 10 | 252 | Drawing-information record. MetalMan Help describes title, description, drawing identification, revision and approval data. Field boundaries are unverified. |
| 100 | 252 / 508 | Starting stock. The two observed 2.0 parts use 508, the earlier parts use 252. |
| 200 | 252 | Design note. Read the string up to the first NUL and treat the remaining bytes as opaque. |
| 300 | 252 | Tool definition. A part can redefine a tool key later in the stream. |
| 400 | 380 | Operation. The length is the same in both layouts. Several field offsets shift in 2.0. |

The observed order starts with 0, 10 and 100, followed by notes if present and interleaved tool and operation records. `AIRPLANE.MMO` repeats five tool keys. Keep every definition and resolve each operation to the latest preceding definition with the indicated key. The reader emits that definition's file offset with the operation. Tool IDs are opaque 32-bit keys. Do not infer a shop's published tool number or a globally unique identity from one.

### Stock (kind 100)

| Offset | Type | Meaning |
| ---: | --- | --- |
| 8 | f64 | Actual thickness in inches |
| 16 | f64 | Starting length, X, in inches |
| 24 | f64 | Starting width, Y, in inches |
| 72 | NUL-terminated, space padded | Material field in the 32 bytes before the alloy |
| 104 | NUL-terminated, space padded | Alloy/temper field starting here |
| 204 | text | Stock description in the observed files |

The part plane is XY. The usual stock origin is its lower-left-bottom corner with Y up in Top view. The part origin can be reassigned in the UI. Version 2 adds stock referencing. This reader reports the stored stock dimensions and leaves the extra bytes opaque.

### Tool (kind 300)

| Offset | Type | Meaning |
| ---: | --- | --- |
| 0 | u32 | Tool key used by operations |
| 8 | u32 | Tool kind |
| 16, 24, 32 | f64 each | Tool direction, of unit length in the samples |
| 40 | f64 | Rotation-like parameter, interpretation unconfirmed |
| 48 | character field | Tool name |
| 124, 128, 132, 136 | i32 each | Size words. Meaning depends on the tool kind. Linear tool quantities here are commonly in 1/10,000 in. |

| Tool kind | Observed tool |
| ---: | --- |
| 20202 / 20207 | Drill / standard tap |
| 20300 / 20301 / 20302 / 20303 | Round / square / oval / rectangular punch |
| 20304 / 20306 / 20307 / 20308 | D / hexagon / D-shell / corner-radius punch |
| 20400 / 20404 / 20405 | Angle brake / offset brake / bottom brake |

Round-punch and drill sizes at 124 are their diameters in 1/10,000 in. Square, rectangular and oval punches have two dimensions at 124 and 128. Specialty punch and tap words should be read in their own tool context. An angle or bottom brake stores twice the inside radius at 124, so divide by 20,000 to get inches. The bottom-brake value 50 represents the nominal zero radius option (0.0025 in in the data). The sole offset brake stores its twice-radius at 132 instead. The stock, direction, names, pattern words and all four raw tool-size words are available from the reader.

### Operation (kind 400)

| Version 0.11–1.1.0 | Version 2.0 | Type | Meaning |
| ---: | ---: | --- | --- |
| 0, 2 | 0, 2 | u16 each | Raw pattern words. `1, 0` is common for single hits. Arrays include pairs such as `4, 2`. |
| 4 | 4 | u32 | Tool key |
| 8 | 8 | u32 | Operation ID |
| 12 | 12 | character[16] | Operation name |
| 28 | 32 | u32 | Reference flags (raw) |
| 32, 36, 40, 44 | 36, 40, 44, 48 | u32 each | Reference words (raw) |
| 64, 72 | 68, 76 | f64 each | X and Y distance corrections for bend references |
| 204 | 216 | f64 | Meaning unknown. Appears as 2.0 for many dragged operations and zero for others. |
| 212 | 224 | f64[3] | Resolved start point |
| 236 | 248 | f64[3] | Resolved end point |
| 260 | 272 | f64[3] | Operation direction, including the bend angle in Z for brakes |
| 284 | 296 | f64 | Operation rotation, in degrees |

A brake's angle is `90 × abs(direction_z)`. Negative Z bends up and positive Z bends down. The earlier workshop compared Properties against all 65 bends in 15 supplied parts. That includes 15°, 30°, 60°, 70°, 75° and 90° examples, with both bend directions. A brake's direction X and Y are zero in those files, including parts whose bend lines run diagonally across the sheet. Use the operation endpoints for the direction of the bend line. The operation direction vector is of unit length for non-brake operations in the observed set.

The clearance between a bend centerline and the start/end of its curved strip is half the **bend allowance**. For angle A in radians, inside radius r, thickness t and K-factor K:

```text
neutral radius = r + K × t
bend allowance = A × (r + K × t)
bend deduction = 2 × (r + t) × tan(A/2) − bend allowance
```

The K-factor is called Neutral Radius in Properties. Help says its default comes from the material library. The workshop's sample bends used 0.40 except the stainless-steel example STAPLER (0.31). Storage of a user-supplied K, deduction, allowance, hem or angle greater than 90° is unverified. The formula reproduced the deduction shown for the 65 supplied bends using those defaults. In the new 90° trial the dialog reported K 0.4000, allowance 0.0805 in and deduction 0.0820 in for 0.0500 in sheet and a 1/32 in radius.

The X/Y correction words are neither the bend strip width nor the angle. The earlier workshop checked that all 23 nonzero correction values can be accounted for by a signed sum of as many as two contributions. For an outside reference a contribution is half the bend deduction. For an inside reference it is `allowance/2 − r × tan(A/2)`. The combinations of flags that select these signs and offsets remain unmapped.

For a folding implementation, use the resolved centerline. The flat strip of width equal to the allowance becomes an arc around that line. Keep the rest as planes and offset both surfaces for thickness. The earlier work reproduced QuikSpec overall bounds for SAMPLE1, SAMPLE3, COVER2, SAMPLE5 and CHASSIS2 along their straight-section bend axes. That check covered signs and multiple bends. It did not cover diagonal bends, corner trimming, offsets as a complete solid, or arbitrary sequences on folded faces.

### Compatibility checked

I opened one representative of every bundled version in the demo with File > Open and observed it rebuild on screen. The reader consumed all 663 records and verified their checksums across all 36 installed samples, including 133 tool records and 344 operations. It also rejects truncated and checksum-damaged input. These are compatibility checks on the supplied examples.

| Header version | Parts tested by reader | GUI representative |
| --- | ---: | --- |
| 0.11 | 1 | TUTOR1.MMO |
| 1.0 | 14 | SAMPLE1.MMO |
| 1.0.5 | 1 | FOOTSPRT.MMO |
| 1.1.0 | 18 | Template/PANEL19A.MMO |
| 2, 0, 9 | 2 | SAMPLE5.MMO |

The full corpus is in the installed `C:\MM\Files\sample` tree. No vendor-supplied drawing files are included in the new fixture set.

## DXF, solid export, fabricators and reports

- **DXF**. The four supplied files are ASCII group-code/value pairs with CRLF. The HEADER sections are empty, so there is no explicit `$ACADVER` or units variable in these samples. `CHASSIS2.DXF`, `COVER2.DXF` and `SAMPLE5.DXF` identify themselves as 3-D Wireframe Model. They use LINE, ARC and CIRCLE, with POLYLINE/VERTEX/SEQEND in COVER2 and TEXT in SAMPLE5. Observed layer names include `MM_WIREFRAME`, `MM_MESH`, `MM_NOTES` and `MM_INFO`. `SAMPLE5T.DXF` is a 2-D Wireframe Template with LINE, ARC and TEXT, and visible operation marks on `MM_OPS`. Layer creation is configurable. Read the actual DXF structure, including BLOCKS and ENTITIES.
- **MMS**. Help describes this as the full program's export of the internal solid geometry for translators. No MMS specimen or Geometry Export Specification was found in this installation. The evaluation's Solid Model export produced no file.
- **MMV**. The installed 157,768-byte `METALMAN.MMV` starts with `MetalMan Vendor File\n\\x1` (the backslash is literal), followed by binary data and the sample shop name. This is the fabricator inventory and cost database, a different container from MMO. The installed example includes stock, machine and tool data. Its detailed layout and ShopEdit output remain unverified.
- **TXT reports**. The program writes fixed-width, CRLF-terminated QuikSpec (`MECHRPT.TXT`), QuikQuote (`COSTRPT.TXT`) and QuikProto (`OPRPT.TXT`) in its working/application directory. QuikSpec uses Windows text including byte `B3` for the superscript three in cubic inches. Opening a report can overwrite the previous report of that name. For the new part, QuikSpec and QuikQuote both finished. QuikProto wrote a prefix and then faulted. See [drawings/README.md](drawings/README.md).
