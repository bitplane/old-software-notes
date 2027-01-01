# CADRE's files, from our own test models

The questions of `cadre-model.md` in the formats notes, tried out in CADRE 1.02 with models that we typed ourselves. "Checked" means that the file was saved by the program, matched what was typed, and that a separate frame program written for this (`tools/fecheck.py`) gave the same movements as the program, to about one part in ten million.

## Layout of a `.FEM` (checked on 68 models, 1 January 2027)

Text, CR LF, Windows code page (accents in titles and names are single bytes, read as cp1252). Line 1 `[CADRE102]`, line 2 `0,0`, then sections in this order: `[Title]`, `[Operation]` (1 loads, 3 vibration), `[Size]`, `[Definitions]`, `[Nodes]`, `[Elements]`, `[Bounds]`, `[Loads]`, and for vibration `[SIC]`, `[Inertia]`. Numbers are written as Visual Basic does: `.00125`, `-125000000` up to 15 digits, then `2.5E+07`, `1E-90`.

**`[Size]`, first line, ten numbers, all but two known from the file itself:**

| Place | Meaning |
|---|---|
| 1 | nodes with a beam on them |
| 2 | nodes without (marked 1 in `[Nodes]`) |
| 3 | always 3 (nodes of a beam, a guess) |
| 4 | always 6 (movements of a node, a guess) |
| 5 | beams |
| 6 | 3 in every file we made, 0 in two samples |
| 7 | values per beam: 4, or 8 if any beam is tapered or pinned |
| 8 | rows in `[Bounds]` |
| 9 | rows in `[Loads]` |
| 10 | definitions |

**`[Definitions]`:** name, type (1 straight, 2 tapered, 3 pinned), 4 or 8 values. A definition that no beam uses stays. Without Define the section is empty.

**`[Nodes]`:** x, y, z, number, 1 if no beam is joined. Sorted by number, the unjoined ones last.

**`[Elements]`:** two lines for a beam. First: name, type, numbers of the first, second and third node, **number of its definition** (1 = first in `[Definitions]`, 0 = none), 0, 0, then the **places of the three nodes in `[Nodes]`** (1-based). Second: a space, then the values. The name is made of the two node numbers, `0001.0002`, cut to nine characters: `12345.678` for 12345 and 67890, `0000.-   ` for 0 and -5. Don't take node numbers from it.

**`[Bounds]` and `[Loads]`:** eight fields: **place of the node in `[Nodes]`**, six values, **the node's number**. With Autosort on the two agree. In `[Inertia]` there is only the number.

A beam deleted in Edit leaves its nodes (now marked 1), their loads and its definition in the file. The program then opens it but won't solve: "Improper node in load".

**A trap that writes a wrong file.** With Tools, Disable Autosort and "Sort Now?" answered No, `[Nodes]` is still written sorted, but the first field of `[Bounds]` and `[Loads]` counts in the order typed. The program goes by the place, so it holds and loads the wrong nodes (`fine/MESSNS`).

**Text reports** (Print Input, Print Results, to a file): same data as text, with date and time on top, fields apart by nothing but spaces, Tab, the byte 0x15 (listed as "Arrow ->"), comma or semicolon. Coordinates to 4 decimals, results to 4 digits.

**Results of Solve, Incr. Displacement** are saved as an ordinary `.DTA`.

## Which way is up, and how a beam is turned

**No axis is up by itself.** All three are alike for the sums, and there is no gravity: a load has a direction because you type it as X, Y or Z. In the picture, before you turn it, **X runs to the right and Y runs up**, so a load of -Y bends a beam down on the screen. Z comes towards you, right-handed. The program's own samples also have Y up.

**The third point.** Checked with four equal beams that differ only in their third point (`TURNED`), each with the same load of 300 N down on its end:

| Third point, seen from the beam (along X) | Down | Sideways, Z | What it shows |
|---|---|---|---|
| straight up, +Y | 0.6614 | 0 | EIz is the one that resists bending in the plane of the three points |
| +Z | 1.4881 | 0 | turned by 90 degrees, EIy does |
| up, leaning 30 degrees towards +Z | 0.8681 | +0.3580 | the beam gives way towards its weak side |
| up, leaning 30 degrees towards -Z | 0.8681 | -0.3580 | the mirror image, so the sign is settled |

So: x runs from the first node to the second. z = x × (third point - first node), y = z × x. y lies in the plane of the three points, on the side of the third point. How far away the third point is makes no difference. Any node can be the third point, also one of the structure's own (`LOADS6`, `SPACE`).

**Watch the names.** `EIz` is about the beam's own z axis. A bar that stands 60 high and 40 wide, with its third point straight above it, needs the big number (40 × 60³ / 12) in EIz, not in EIy.

## Units

None are named in the file, and the program never asks. It only multiplies, so any set works that belongs together. Checked in N and mm, and in pounds and inches (`INCHES`). Turning is in radians. Frequencies are in cycles per second if the masses fit: tonnes for N and mm, kg for N and m, and lb·s²/in for pounds and inches.

## Changes for the page

1. **The results end in `.DTA`**, not `.DT`. `.DT_` is only the packed name on the disk.
2. **`[Size]`**: see the table above. With 8 values per beam, straight beams are padded with four zeros. The program's own report calls the 7th "Properties per Element".
3. **`[Size]` has two lines in our files, not three**: the counts, and one line of 32 zeros. The samples were made by an older version: `0,0` and a line of 30 zeros. A reader should look for the next line in brackets.
4. **Type 2 is the tapered beam** (`TAPER`). Its eight values are AE, EIy, EIz and JG at the first node, then the same four at the second. They run in a straight line in between, and the bending is right for that: 1.0690 against 1.0690 worked out by integration.
5. **Type 3, the last four values** are about y and z at the first node, then y and z at the second, as the page has it. Checked with one pin at a time (`PINS`). **Values between 0 and 1 are allowed**: f means a spring of K = 2 EI / L × f / (1 - f) between the joint and the beam's end.
6. **A definition isn't in quotes**: name, type, then 4 or 8 values. For a straight beam there are four empty places after its four values (`,,,,`). A name can't hold a comma, as far as we could see. *(not tried)*
7. **A support can also be a movement.** A number other than 0 and `1E-90` pushes the node there: `-5` sinks it 5 mm, and 0.002 in the last place turns it by 0.002 radians (`SETTLE`).
8. **Node numbers can have decimals and any order** (`IDENTS`).
9. The title is in quotes. The program refuses quotes and commas in it, but **it can hold a line break**: Return in the title box is saved as one, and the file opens again (`TURNED`). So don't read the title as one line.
10. **Nodes are sorted by number when the file is saved**, and the ones that no beam is joined to come last, marked 1. That is mostly the third points, but also a loose node (`EDITED`, node 101). The mark means "not joined", not "third point". Beams keep the order in which they were typed. When the screen editor splits one, the first part keeps its place and the second goes to the end.
11. **`[SIC]` can't be trusted.** It holds the last such file the program made in that session, or `NoSIC`. In `OFFSETM.FEM` it says `vibrate.sic`, which belongs to another model.

## A vibration model

`[Operation]` is 3. `[Loads]` then holds a mark, 1 or 0, for each of the six directions that may move, and `[Inertia]` the masses:

    node, mass, Ix, Iy, Iz, x, y, z

x, y, z is the centre of the mass, as a place in the model and not as a distance from the node. In `OFFSETM` it is 950, -120, 680 for a node at 800, 0, 600. The moments of inertia are about that centre. Checked: all 8 frequencies are the same as ours, and so are the shapes. They were not with the centre put at the node. A mass only counts in the directions with a 1.

## Results, `.DTA`

Plain text, one value per line, or several with commas. There are no names in it, so it can only be read together with its `.FEM`. The nodes come in the order of the `.FEM`, without the ones at the end that no beam is joined to.

- **Loads:** `6 x nodes, 1`, then six values for each node: X, Y, Z, and the turning about them. No forces are saved. The program works those out again.
- **Vibration:** `6 x nodes, 3`. Then the number of modes, of directions marked, of nodes with a mass, and of ways in which the model floats freely (0 when its supports were used). Then for each mode its frequency in cycles per second and one value for each marked direction. After that, for each of the six directions of every node, one value for each mode. The size of a shape means nothing by itself.

Results of a vibration without supports look the same (`VIBFREE`).

## `.SIC`

How much each marked direction moves for a load of 1 in another. First their number n, then the upper half of the table: n values for the first, n - 1 for the second, and so on. The program writes it by itself next to the model, before it works out a vibration.

## The program's own samples

All 6 of its bending samples and all 22 of our models agree with our own sums. An earlier version of this page said that `BRIDGE` was 9% off. That was our mistake: its pinned joints turn freely, and our solver took the rounding noise of those turns for stiffness. Now it agrees to 3 parts in 100 million.

The fourth number on the second line of a vibration `.DTA` says in how many ways the model floats freely. It is 0 when the supports were used. `TUNEFORK` has 3: it was solved floating, and with that all its frequencies agree (440.006 cycles per second for the first). `RING` and `AIRPLANE` agree in the same way, to about 1%.

`MESH` doesn't agree: only some of its frequencies are the same. `SAMPLES.TXT` says that this model is there to show the trouble that the program has with equal frequencies. So **don't trust the vibrations of a model that swings equally fast in two ways,** such as a square post, without checking them.

## Not known

- The 3rd, 4th and 6th numbers of `[Size]`, the line of 32 zeros, and the two zeros in the line of a beam. They never changed, also after Re-Identify, Re-Order, Sort and deleting.
- DXF (needs a licence).
