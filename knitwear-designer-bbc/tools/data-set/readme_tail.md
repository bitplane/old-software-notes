
## Things these show

- The chest size is kept in an integer variable: `raglan-fractions` types chest 60.5 and the body is that of chest 60 (the other lengths keep
  their fractions).
- `raglan-neckline-up` differs from `raglan-neckline-flat` in the file, but their printed instructions are byte for byte the same: the
  instructions stop at the height of the neck point.
- In the editor **D then RETURN removes the point after the one you were on** (`free-front-delete`: point 3 stays, point 4 goes).
- A design left before the end (`raglan-abandoned`) leaves a 16384-byte file of zeros under the name PATTERN.
- Front pieces are stored mirrored (to the right of the centre line) and, in Freehand, with one extra point 2 stitches inside the last but one.

- An unmirrored Freehand back with 22 points (the program's "No room" limit) stops at Edit for front with "Subscript at line 100" and leaves no
  pattern; `free-most-points` has 21, the most that goes through.
- After **Finished? N** in the front edit, the editor comes up twice (RETURN, RETURN) before the question is asked again.
- Pictures that look alike for a reason: `free-past-centre` looks like `free-base` because the part past the centre line lies under its own
  mirror image; `free-same-point` because a line of no length shows nothing; a style's back looks the same whatever the neckline, and the front
  and back of an unedited Freehand piece are mirror images. The files differ.
- Edit Pattern puts the centre line where it likes: wide pieces (`raglan-tension-15`) run off the right, tall ones (`raglan-chest108`) off the top.
- `free-back-edit` and `free-side-slant` are byte for byte the same: a point moved in the editor and a point put there to begin with cannot be
  told apart (no history is stored).
- `drop-chest90`: the sleeve head crosses over itself. That is the program's own arithmetic for a chest large beside the wrist length.

## Not here, and why

- The program has no curves, text, colours, styles or layers: a file is three outlines, the unit and the tension.
- **Edit Pattern does not save**, so there is no "edited and saved again" file. The edits here are those made while designing.
- Save? N writes nothing. A second design replaces PATTERN; keeping one is done outside the program with `*RENAME` (same bytes).
- No other format: the file is 17 bytes of header and, for each of three pieces, 15 bytes and 10 a point.
