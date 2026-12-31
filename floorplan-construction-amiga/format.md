# FLO 2.0 picture and room formats

FLO 2.0 has one drawing-save command, **Save IFF**. Its `.FCSPic` files are Amiga IFF ILBM images. The program uses raw screen files for its clipping libraries. The raw files were supplied with the program and are read by **Load Room**. The program provides no save command for them.

The layout below was checked against six newly saved pictures and all five pictures from the September 1990 program disk. All 11 files are 32,096 bytes, with the same 96-byte prefix and the same chunk sizes. The new drawings reopened after a cold start. FLO also loaded a test picture whose single plane was re-encoded with ByteRun1, and accepted a typed `.iff` filename. For general ILBM conventions, see the [AmigaOS ILBM specification](https://wiki.amigaos.net/wiki/ILBM_IFF_Interleaved_Bitmap).

## FCSPic

All multibyte values are big-endian. Offsets in this table are decimal and count from the start of the file. Each chunk starts with a four-byte ID and an unsigned 32-bit payload size. IFF pads odd-sized payloads to an even boundary without counting the pad in the chunk size.

| Offset | ID | Payload size | Contents in FLO 2.0 output |
| ---: | --- | ---: | --- |
| 0 | `FORM` | 32,088 | The four-byte type `ILBM`, then the five chunks below. |
| 12 | `BMHD` | 20 | Width 640, height 400, X and Y origin zero, 1 bitplane, masking 0, compression 0, pad 0, transparent color 0, X/Y aspect 10:11, page width 640 and height 400. |
| 40 | `CMAP` | 6 | Two RGB byte triples, `F0 F0 F0` and `00 00 00`. |
| 54 | `CAMG` | 4 | Raw word `0xFFFFC004`. The low word includes the Amiga HIRES and LACE mode bits. Preserve the raw value. |
| 66 | `CCRT` | 14 | Standard color-cycling chunk. All bytes are zero in these files. |
| 88 | `BODY` | 32,000 | One uncompressed bitplane starting at byte 96. |

Each scanline occupies 80 bytes. Rows run top to bottom. Bit 7 of the first byte is X=0, bit 0 is X=7, then the next byte continues the row. Zero selects the light color and one selects black. For the wider ILBM convention, row sizes are rounded up to a whole 16-bit word.

The six samples have no other chunks, end immediately after the bitmap, and carry no user metadata. The page frame, printed program name and signature are pixels near the border. Their exact pixels can vary with the screen state at save time. In `StudyGrid.FCSPic` the System and Edit panels are painted into the image. The ruler units, drawer path, undo state and selected object sheet have no records. A pasted wall, a hand-drawn segment, grid dots and a clip's built-in lettering all go through the same bitplane.

## What the test drawings in testdata/fine/ show

49 files made with Save IFF, one thing at a time; `testdata/fine/README.md` has the exact numbers. All 49 parse with `read_flo.py`, have the same first 96 bytes and are 32,096 bytes long, and each was loaded again in a restarted FLO and matched its file pixel for pixel over x 8-631, y 8-391.

- Pixel (x,y) is at file offset `96 + 80*y + x//8`, bit `7 - (x&7)`. Row 100 starts at offset 8096.
- Line ends are included: a line (100,100)-(300,100) is 201 pixels. Drawn end points landed on even rows only (asked for 101, 121, 143; got 100, 120, 142); x can be odd. This was in FS-UAE with its pointer following the host.
- Saving twice, saving with the panels hidden, and loading a file and saving it under another name all gave byte-identical files.
- Outside x 8-631, y 8-391 (the frame) 47 files are identical. GRIDSE and GRIDSMMET differ there only by small-grid dots near x 634-635.
- Erase clears its dragged rectangle, ends included (x 180-220 takes 41 pixels of a line), but leaves Large Grid dots inside it.
- Undo Last of a line left the line's first pixel. Undo Last of a paste left nothing of it.
- Large Grid chosen after drawing a line gave the same page as Large Grid on a blank one: the line was replaced.
- A paste adds the clip's black pixels to the page. Where a line lay under a door swing, one pixel of the line was gone.
- A clip's pixels equal the pixels of the library sheet inside the dragged rectangle. Ink on the rectangle's own outline can be left out (up to 1 pixel at each side, 2 at top or bottom). Turn 90 is an exact quarter turn clockwise; the two Flips are exact mirrors.

## Raw room sheets and program screens

The 19 sheets on FLO DATA and the `Cover` and `Main7` files on FLO have the same 32,064-byte layout. The first 32,000 bytes are the 640 × 400 bitplane in the order above. The last 64 bytes are 32 big-endian Amiga RGB4 entries. Entry zero is `0x0FFF` and entry one is `0x0000`. The bitplane addresses only these first two entries. For an 8-bit RGB image, multiply each 4-bit component by 17.

The room images have no self-identifying header or embedded object names. `Rooms` is a separate text list in the Amiga single-byte character set. It starts with the decimal count `19`, followed by a quoted filename per line, in menu order. The byte for `¼` is `BC` hex. For a native drawing reader, identify `FORM ILBM` by header and use explicit resource context to identify raw screens.

## Shared drawing model

FLO adds no CAD entity or new model point. A whole plan fits the existing raster-picture case. The test pair `Corner` and `CornerLine` changes 143 marks on one row inside the page, plus 160 pixels in the border. The new pixels are the line itself. The room and furniture clips cannot be recovered as independent objects from their stamp. The English and Metric grid pair changes dot spacing in the bitmap with an identical header. Any model-scale estimate from those dots is an interpretation of the picture.

## Reference reader

`read_flo.py` uses only Python's standard library. It parses the IFF chunk lengths and pad bytes, decodes uncompressed and ByteRun1 one-plane images, and can turn a picture or raw room sheet into an RGB PPM. The Python API returns the palette, raw mode/aspect and chunk directory, the decoded bitplane, and a top-down row iterator.

```sh
python3 notes/read_flo.py testdata/Study.FCSPic --ppm Study.ppm
python3 notes/read_flo.py --room path/to/extracted/Walls --ppm Walls.ppm
```
