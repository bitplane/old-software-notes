# Five Black Belt picture formats, worked out from the programs

## How to read these notes

Every statement carries a mark.

- `[run]` I ran the original code and saw it happen.
- `[code]` I read it in the original code and did not run that path.
- `[guess]` I think so, but nothing proves it.

A mark at the end of a paragraph or at the top of a list covers all of it, unless a line has its own.

Addresses are positions in the `.flat` picture of the program named, in hex. For the three small modules they are positions in the module flattened the same way. Where no program is named for TRIM, masks and films, the address is from rt1.60.

"R/t programs" means rt1.00, rt1.06, rt1.50c and rt1.60. "Older programs" means early, 9.20, 9.23 and 9.51.

All numbers in the files are big-endian. "Stray memory" means the original uses bytes that were never set, so the result can differ from one run to the next. `read.py` refuses most of those files. The index of cases marks them `undefined`.

What "run" means here: the small PMBC modules ran whole under vamos. Everything else ran as single routines under machine68k, with my own stand-ins for the file calls, the memory calls and the windows. I never ran a full program with its screen.

All 18 genuine files give the same pixels in `read.py` as in the original routines. For PMBC that is rdpmbc. For TRIM it is all four R/t programs. For masks and 16-colour films it is all eight programs. For 256-colour films it is the four R/t programs. For brushes it is reg-paint, upb8rd and hame-convert. `[run]`

---

## 1. PMBC

Programs: `rdpmbc` (reads), `wrpmbc` (writes). They are the same in every release. The main programs from 9.51 on call them through the script `PMBC.rexx`. `[code]` rt1.60 b09c0.

### Layout

| bytes | meaning |
|---|---|
| 4 | `PMBC`, or `PmBC` when there is a mask |
| 2 | width |
| 2 | height |
| rest | blocks of 8x8 pixels, left to right, then down |

There are no lengths, no palette and no end mark. `[run]`

A block at the right or bottom edge still holds 64 pixels. The reader drops the ones outside the picture. `[run]`

### Block

A block starts with a control byte. The top three bits say how the colours are shared (rdpmbc 3f5e). `[run]`

| top bits | what follows |
|---|---|
| 0x00 | one plane, used for R, G and B |
| 0x20 | plane for R, then a control byte and a plane for G and B |
| 0x40 | plane for R and B, then a control byte and a plane for G |
| 0x60 | plane for R and G, then a control byte and a plane for B |
| 0x80 | planes for R, G and B, each after the first with its own control byte |
| 0xA0 | no plane. The whole block is grey, value = low five bits |
| 0xC0 | the same, value = low five bits + 0x70 |
| 0xE0 | the same, value = low five bits + 0xE0 |

The low five bits of the control byte are the mode of the first plane. In later control bytes the reader looks only at the low five bits.

In a `PmBC` file each block ends with one more control byte and a plane for the mask. This is also true after a solid grey block. `[run]`

### Plane modes (rdpmbc 3dfc) `[run]`

| mode | data | meaning |
|---|---|---|
| 0 | 1 byte | all 64 pixels have this value |
| 1 | length byte, then that many bytes of PackBits | 8 bit planes of 8 bytes, high plane first. The resulting 64 values go into the block in spiral order |
| 2 to 23 | *mode* palette bytes, then bit planes of 8 bytes, high plane first | palette indexes in normal order. Mode 2 has 1 plane, 3 to 4 have 2, 5 to 8 have 3, 9 to 16 have 4, 17 to 23 have 5 |
| 24 | 64 bytes | raw |
| 25 | length byte, then PackBits | 64 values in spiral order |
| 26 | start, step | value changes along the row, all rows alike. Each value is the last one minus the step |
| 27 | start, 7 steps | as 26, with its own step each time |
| 28 | start, step | as 26, but down the column |
| 29 | start, 7 steps | as 27, but down the column |
| 30, 31 | | error. The reader prints "Encountered unknown state" and stops |

Sums wrap at 8 bits. PackBits code -128 does nothing.

The spiral starts top left, goes right along the top row, down the right side, back along the bottom, up the left side, and inwards. The table is at rdpmbc 4a52 and in `read.py`.

### What the reader refuses `[run]`

- wrong first four bytes: code 0x14
- header cut short: 0x28 or 0x29
- picture size not the same as the buffer the main program offers: 0x2A
- a mask in the file and no mask buffer in the main program: 0x15
- file that can't be opened: 0x33
- data that ends early: various codes from 200 up
- modes 30 and 31

### What the reader accepts and the writer never makes `[run]`

- Width or height 0. It returns success and reads nothing more.
- Extra bytes at the end. It ignores them.
- PackBits code -128.
- A run in mode 1 that goes past the end of the block. The extra is dropped.
- A length byte in mode 1 or 25 that is larger than needed. The rest is skipped.
- A run in mode 25 that goes past the end. The reader then takes positions from beyond the spiral table, so it writes pixels at stray places.
- Packed data that is too short, or a palette index past the palette. The pixels come from stray memory. `read.py` refuses these two.

### Bugs in the writer

The writer checks for odd sizes with two variables that nothing ever sets (wrpmbc 5744 and 5746), and at 349a it assigns where it should compare. `[code]` The result is lost pixels when neither width nor height is a multiple of 8. `[run]`

- Height above 8: in the top right block, every row from (height mod 8) down is overwritten with the block's first pixel.
- Width below 8 and height above 8: the same happens in the first block.
- Height below 8 and width above 8: in every block, every column from (width mod 8) on is overwritten.

I saw 16 pixels lost at 12x12, 16 at 20x20, 20 at 5x20, 24 at 20x3 and none at 12x16. The file is well formed. A reader can't know that the pixels are wrong.

The padding pixels of edge blocks come from the next row or from beyond the buffer. They don't show, but two writes of one picture can differ. `[run]`

### Genuine files

`pmbc-modes.pmbc` comes out of wrpmbc byte for byte the same. The other three come out with the same pixels, but some blocks use another mode or other padding. In `Balls.pmbc` 42 of 2000 blocks differ in the mode chosen, so a slightly different writer made it. `[run]` for the difference, `[guess]` for the cause.

---

## 2. TRIM

Programs: rt1.00 and later. The older programs have no TRIM. `[code]`

| | rt1.00 | rt1.06 | rt1.50c | rt1.60 |
|---|---|---|---|---|
| reader | 9d788 | abc3a | b525a | b022a |
| writer | 11a418 | 1272e8 | 130f24 | 134d48 |

### The file

An IFF `FORM` of type `TRIM`. The writer makes these chunks in this order. `[run]`

| chunk | contents |
|---|---|
| `BMHD` | 20 bytes: width, height, 0, 0, depth 24, masking 0, compression 1, 0, 0, aspect x, aspect y, width, height |
| `DPI ` | two words, x and y |
| `RGBT` or `MONO` | the picture. `MONO` if R, G and B are the same everywhere |
| `MSK9` | only with a mask |
| `ANNO` | only with a note. Ends in a zero byte, padded to an even length |

### RGBT and MONO

`RGBT` is three planes, R then G then B. `MONO` is one plane. Each plane starts at an even position in the chunk. `[run]`

A plane is one coded block of 256 values, the step table, and then one coded block for each tile. Tiles are 16x16 pixels, left to right, then down. Edge tiles are smaller. The tile size is a variable at 1fc1b8, always 16. `[code]`

Step table. Define unzig(v) as v/2 for even v and -(v+1)/2 for odd v. Keep a running sum, starting at 0. For each of the 256 values add unzig(value) to the sum, modulo 256. The step for that index is unzig(sum). `[run]`

Pixels. Each pixel is (guess + step[index]) modulo 256, and the guess comes from pixels already done, across tile borders. `[run]`

- top left pixel: 0
- rest of the top row: the pixel to the left
- first column: the pixel above
- elsewhere, with L = left, U = above, C = above left: U if |L - C| < |U - C|, otherwise L

### Coded block (162858, bit reader 16b622)

First byte: `a` in the high half, `c` in the low half. If `c` is not 0 or 8, a second byte follows with `e` and `f`. These are bit widths. `[run]`

- `a` = 15: one byte follows, and every value in the block is that byte.
- Otherwise read each value in up to four steps, high bit first. Read `a` bits. If they are not all ones, that is the value. If they are, read `c` bits and add 2^a - 1. If those are all ones too, read `e` bits and add a further 2^c - 1. If those are all ones, read `f` bits and add a further 2^e - 1. The sums of these offsets stop at 256.
- A width of 8 has no escape: 255 is then a normal value.

The block ends at a whole byte. My reader's version of this gave the same values and end position as routine 162858 in 3072 random blocks. `[run]`

The reader also accepts `a` = 0, `a` = 9 to 14 and `c` = 0. The writer never makes these. For widths of 9 and up the reader takes its mask from the text that follows the mask table in memory (1fc1c5, "- Saving"). `read.py` copies that. `[run]`

### MSK9

One mask byte per pixel, packed over the whole picture without regard to rows. The code byte is signed. `[run]`

- above 0: repeat the next byte that many times
- 0 or below: copy that many bytes (0 copies none)

If the data is short, the rest of the mask is 0. An empty chunk gives a mask of all 0. Extra data is ignored. If the last literal runs past the end of the chunk, the reader copies stray memory. `[run]` `read.py` puts 0 there.

### The MSK9 writer damages masks

This is the bug that matters most, since every program has it, from early to rt1.60, and it also hits the ordinary 24-bit IFF files. One save routine makes both kinds: at 134f3e it picks the picture chunk, and at 134f88 it writes the mask for either. `[run]` for the mask writer in early, 9.20 and the four R/t programs. `[code]` for 9.23, 9.51 and for the IFF files.

The writer (88c62; rt1.50c 91386, rt1.06 86f42, rt1.00 78ab2, 9.51 d90de, 9.23 b7ef6, 9.20 e4016, early de3e0) stores the values of a literal one place too late.

- If the mask starts with a literal, a stray byte comes first and the values follow, moved by one.
- In any later literal the first value is right, the second is a stray byte, and the rest are moved by one.
- The value pushed off the end is the same as the first value of the next code, so it isn't lost. Only a full literal of 127 loses its last value.
- If the mask ends in a literal, the count byte is left over from the code before, and the last pixel is lost.

Example: the mask `1 1 1 2 3 4 5 6 6 6 6` became `03 01 fb 02 00 03 04 05 03 06`, which reads back as `1 1 1 2 0 3 4 5 6 6 6`. `[run]`

A mask made only of runs of two or more is safe. That covers most hard-edged masks. Soft masks and dithered masks get damaged.

The genuine file `trim-thin.trm` has the damage. It has five literals, and each has two equal bytes next to each other near its start, which a literal can't have. `[run]`

Such files can mostly be repaired. `repair_msk9` in `read.py` does it, and `read()` does not use it. I tested it on 4000 random masks written by rt1.60. In the 983 that lose nothing it was right every time. In the other 3017 it was right in 3016 cases, apart from the pixels it reports as guesses. On very small masks of up to 14 pixels it can misjudge where the last code starts: 164 of 3000 were wrong. On `trim-thin.trm` it changes 138 of 900 pixels and leaves an even one-on, one-off pattern. `[run]`

### Bug in the reader of rt1.06, rt1.50c and rt1.60

If the width is a multiple of 16 plus 1, the last tile in each row is one pixel wide. The fast routine at 16b5d0 doesn't set up its counter for that, and those tiles come out wrong. rt1.00 reads them right. The files are fine: all four programs write the same bytes, and `read.py` follows rt1.00. `[run]`

### What the reader does with odd files

All `[run]` in rt1.60 and rt1.00, with the same result.

Accepted:

- `FORM` type `ILBM` with an `RGBT` or `MONO` chunk in it
- a nested `FORM`
- unknown chunks, which it skips
- a short `BMHD`. The missing bytes count as 0
- two `BMHD` chunks: the last one before the picture counts
- no `BMHD`, or one after the picture: a picture of 0x0
- width or height 0
- `BMHD` masking and compression have no effect on `RGBT` and `MONO`
- a `FORM` length that ends inside the picture chunk
- anything after the end of the `FORM`

Stops reading:

- at a second picture chunk. The first one stays
- after `MSK9`. A note after the mask is lost. The programs themselves write `ANNO` after `MSK9`, so a picture with both a mask and a note loses its note when loaded

Refused:

- depth other than 24
- any other `FORM` type
- a chunk that runs past the end of the file, which includes any file cut short
- an odd chunk without its padding byte
- a `FORM` length that is too long. The picture is already in memory by then, but the reader returns an error. The caller (5a9e2) then tries the plain IFF loader (ac5a6), which takes only `ILBM`, and reports failure. `[code]` for the caller

Returns success with no picture:

- an empty `FORM`, or one without a picture chunk
- a `FORM` length that ends before the picture
- `MSK9` before the picture. The reader still uses the pointer of whatever picture it had, so the full program might write a mask into an older picture. `[guess]` for that last part

Picture data that ends early inside a chunk of the right length gives stray memory, and success.

### BODY inside a FORM TRIM

The same loader takes a plain 24-plane `BODY`. `[run]`

- rt1.06 and later accept packed and unpacked data. If masking and compression are both 1, there is a 25th plane for the mask.
- rt1.00 treats every body as packed and knows no mask plane, so it turns the other two kinds into noise.
- With compression above 1 neither branch runs, and the picture stays black. `[code]`

### Versions

The four R/t programs wrote identical files for nine sizes, and all read the genuine TRIM files alike. `[run]` A reader made from rt1.60 alone reads every TRIM file rightly, as long as it doesn't copy the bug with one-pixel tiles.

---

## 3. IMMK masks

| | early | 9.20 | 9.23 | 9.51 | rt1.00 | rt1.06 | rt1.50c | rt1.60 |
|---|---|---|---|---|---|---|---|---|
| reader | 1daca | 2416a | 2f3fc | 4db3a | 4bd64 | 59778 | 67216 | 59f2e |
| writer | 1e0c8 | 24778 | 2fa38 | 4e176 | 4c3c6 | 59de6 | 67884 | 5a59c |

### Layout `[run]`

| bytes | meaning |
|---|---|
| 4 | `IMMK` |
| 4 | width |
| 4 | height |
| rest | packed mask, one byte per pixel, not split into rows |

The code byte is signed.

- above 0: copy that many bytes
- 0 or below: repeat the next byte (1 - code) times. So 0 is a run of one, and -128 is a run of 129

This is the reverse of `MSK9`, where above 0 means repeat.

The writer stops runs and literals at 126 and writes a single leftover pixel with code 0. Values in the genuine mask are 0 and 1. Any value can be stored. `[run]`

### Odd files `[run]`

- Width or height below 1, or wrong first four bytes: refused, message 0x3A.
- Data that ends early: refused, message 0x4C.
- A last run that goes past the end: accepted. The original writes past the end of its buffer. `read.py` drops the extra.
- Extra bytes at the end: ignored.
- A mask of another size than the picture: stretched to fit, taking pixel (x * mask width / width, y * mask height / height). `read.py` returns the mask at its own size.

When a mask is loaded over another, the user picks replace, OR, AND, XOR or minus. In a mask 0 means outside. `[run]`

### Versions

I ran the 19 mask cases and the genuine mask through all eight programs. Results and rewritten files were the same everywhere. `[run]` A reader made from rt1.60 alone is safe.

---

## 4. Film strips

| | early | 9.20 | 9.23 | 9.51 | rt1.00 | rt1.06 | rt1.50c | rt1.60 |
|---|---|---|---|---|---|---|---|---|
| reader | 2cede | 3386e | 3a9cc | 59460 | 5169a | 5f0c6 | 6d022 | 5fd3a |
| writer | 2d260 | 33bf0 | 3ad5c | 597f0 | 5209a | 5fac6 | 6da22 | 6073a |

### Layout `[run]`

| bytes | meaning |
|---|---|
| 4 | `IMFM` for grey, `IMCF` for colour |
| 2 | kind: 0 = 16 colours, 8 = 256 colours |
| 2 | number of frames |
| rest | frames |

A frame is 96x60 pixels, in 4 or 8 bit planes. Each plane is 720 bytes, 12 per row, and the lowest bit plane comes first. The planes of a frame follow each other whole. There is no palette in the file and nothing between frames.

### Frame order

The file holds the last frame first. Frame number n on the strip, counting from 1, is frame (count - n) in the file, counting from 0. `[code]` 5f4dc, 63912, 631f0. The marker squares in the genuine films agree. `read.py` returns frames in playing order, so its first frame is the last in the file. This is the point to check first if our frame lists differ.

### Colours (62380, 61b02, tables at 19f264)

The program picks the palette from the kind of file. I ran the routine for the two colour palettes and compared them with `read.py`. The two grey ones are read from the code.

- Grey, 16: 4-bit levels 0, 0, 1, 2, ... 13, 15. There is no 14, and 0 is there twice. `[code]` The same table is in every version I looked at (early, 9.20, 9.23, 9.51, rt1.00, rt1.06, rt1.60).
- Grey, 256: level = index. `[code]`
- Colour, 16: the list is in `read.py`. `[run]`
- Colour, 256: index 1 is grey 75, 2 is grey 150, 255 is grey 100. Indexes 3 to 254 are a cube of 6 reds, 7 greens and 6 blues, blue changing fastest. The levels are 255*r/5, 255*g/6 and 255*b/5, rounded down. `[run]`
- Colour 0: the R/t programs set it to 4-bit red 0, green 0, blue 1 for every kind of strip, the last thing they do (622dc). As 8-bit that is 0, 0, 17. The older programs show plain black. `[code]`

The writers never use index 0 for a pixel: the grey 16 formula is min(15, v*15/255 + 1), and in 256 colours 0 becomes 1. `[code]` It can still appear, because changing the depth of an open strip can leave zeros. The genuine 16-grey film has some. An empty frame is all index 1. `[run]`

### Odd files `[run]`

- Kind 5, 6, 7 or above 8, or any negative kind: read as 16 colours. Kind 4 as well. Only 8 means 8 planes.
- Frame count below 1: refused, message 0x4F. The reader leaves the file open.
- Frame count of exactly 1: the reader ignores it and reads as many frames as the open strip has, 10 unless the user changed it. A true one-frame film therefore fails with "ends early". The strip dialog allows 6 to 4000 frames, so the programs don't make one. `read.py` refuses it.
- Data that ends early: message 0x4C. The frames read so far stay in the strip.
- Extra bytes at the end: ignored.
- Grey file on a colour strip, or the reverse: the program asks whether to switch. If the user says no, it refuses.

A file whose kind differs from the open strip: `[run]`

- 16 greys on a 256 strip: index i becomes 17*i.
- 16 colours on a 256 strip: index goes through the list 0, 3, 8, 129, 134, 1, 255, 39, 44, 213, 2, 218, 237, 242, 249, 254.
- 256 colours on a 16 strip: the reader reads all 8 planes and the strip shows only the low 4, so it looks scrambled.

On a screen without interlace the strip shows every other row. `[code]`

### Versions

The older programs have one 4-byte frame count where the R/t programs have kind and count, and they know only 16 colours. `[run]` For any count below 32768 the bytes are the same as kind 0, so a reader made from rt1.60 reads old films rightly.

The other direction fails. An older program sees a 256-colour film as 16-colour, takes the first half of the data as 10 frames of 4 planes and shows scrambled pictures without complaint. `[run]`

---

## 5. UPB8 brushes

| program | reader | writer |
|---|---|---|
| reg-paint-2.23 | 1a46a | 1a958 |
| upb8rd | 30a4 (size), 336c (picture) | none |
| hame-convert | 1b1ee, 1beda | none |

### Layout `[run]`

| bytes | meaning |
|---|---|
| 4 | `FORM` |
| 4 | length |
| 4 | `UPB8` |
| 4 | width |
| 4 | height |
| 4 | mask word |
| 1024 | 256 colours as 00 RR GG BB |
| width * height | pixels, one byte each, no row padding |
| width * height | only if the mask word is 600: mask, 1 = show, 0 = clear |
| 1 | `Z`, only if the length would be odd |

There are no chunks inside the `FORM`, so an IFF reader that looks for chunks will fail.

The mask word: `[run]`

- below 300, signed: its low byte is the clear colour
- 600: a mask follows
- anything else: no clear colour. The writer uses 300

The length the writer stores is the size of the whole file, header included. By the IFF rules it is 8 too large. No reader uses it. The manual describes it as the file size. `[run]`

### Odd files

- reg-paint uses only the low 16 bits of width and height. The other two use all 32. `read.py` follows reg-paint. `[run]`
- Any mask byte that isn't 0 counts as 1. `[run]`
- The top byte of a colour is ignored. `[run]`
- Width or height 0: accepted. `[run]`
- Data that ends early: reg-paint stops with "ferr:" and a number, and the brush isn't usable. upb8rd and hame-convert take the end of the file as pixel value -1 and carry on, so the missing part shows the colour stored just before the palette. They don't refuse. `[run]`
- reg-paint reads each row into about 1000 bytes on the stack and writes from 770. It doesn't check the width, so a wider brush overwrites memory. `[code]`

### Versions

I had one version of reg-paint, so I can't say what earlier ones did.

---

## 6. Other file types these programs define

Named only, not decoded. All `[code]` unless marked.

### Pictures and near-pictures

- **ICAT**, `.icat`, rt1.00 and later. A catalogue entry, one file per picture. It has a header of 0x288 bytes starting `ICAT`, then up to four small versions of the picture. Each is there only if a flag says so. One is raw RGB of up to 96x60. One is 5760 bytes and one is 2880 bytes, which fits 96x60 in 8 and in 4 bit planes. I didn't follow the fourth. The file is written at 22ce2 to 235c4. This one has real pictures in it and is worth a pass of its own.
- **IRAW**, 9.51 and later. Files that start `I1  `, `I8  ` or `I24 `. The main program only recognises them (b07f8 to b0874) and passes them to a separate module, `IRAW`, which isn't in this folder. The names suggest raw pictures of 1, 8 and 24 bits. `[guess]`
- **MFLM**, 9.51 and later. Files that start `MFLM`, passed to a separate module `MFLM` (b0982). I don't know what is in them.
- **HAM-E pictures.** Black Belt's own display mode, saved as ILBM files. reg-paint's manual adds the chunks `ZRNG` and `GTAB` to them for colour ranges.
- **24-bit ILBM with `MSK9`.** The ordinary IFF file of the main programs, with their own mask chunk. It has the mask bug described above.

### Palettes

- **PLT8**, in all versions and in reg-paint, usually `.pa8`. `FORM`, length, `PLT8`, 256 RGB triplets. From 9.51 an optional `STAT` block of 256 bytes follows (10c312).
- **PLT6**, usually `.pa6`. The same idea at 6 bits (10c502). `[guess]` for the 6 bits.
- **Ranges**, usually `.rng`. `PLT8` plus `NUMS` and a count (10c952).

### Settings, not pictures

Four-letter starts I found, with the window title or name next to them in the program: `CSEP` (colour separation settings), `IPBL` (blend graphs), `IPMA` (macros), `PSTG` (paint settings), `TRFM` (transformations), `MPRJ`, `MPTS`, `MTRN`, `MVEL` (morph project, points, transparency curve, velocity curve), `MFLT` (file list), `IPDF` (defaults), `ICHD` (catalogue title). reg-paint has `PCFG` (configuration) and its `.gcf` animation scripts, which are text.

`image-professional` shows none of these names. It looks packed, so I can say nothing about it. `[guess]`

---

## 7. Not settled

- What a full program shows after the odd cases. I ran the load and save routines, not the windows around them. Good ones to try in the full program: `MSK9` before the picture while another picture is open, and a TRIM file of width 17 in rt1.60.
- How colour 0 looks on a real screen, and the two grey film palettes. Both are from the code only.
- The picture modules `IRAW` and `MFLM`, which aren't here.
- Whether any program ever wrote a TRIM with a `BODY`. I found no code that does.

## 8. Files here

- `read.py`: the reader.
- `cases/index.json`: 182 cases. `NAME.raw` is the output of the original. For films `NAME.1.raw` and so on are in playing order. `other_raw` holds the picture or mask that went in, or the output of a version that differs. All 182 results come from running the original.
- `work/`: my scripts. `mkcases.py` rebuilds the cases and the index. `t25.py` compares all genuine files with the originals. `t21.py` runs masks and films in the older programs. `t24.py`, `t26.py` and `t27.py` are the mask bug and its repair.

`read.py` differs from the original on six cases, on purpose. Five depend on stray memory: `pmbc-spiral-overrun`, `pmbc-pack-short`, `pmbc-palette-overrun`, `trim-mask-cut-literal` and `trim-short-data`. The sixth, `film-count-1-ten`, is the film with a count of 1.
