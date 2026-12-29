# Free_Dee files (no header, no version number)
- `.ASC`: CR LF lines `X DEPTH HEIGHT FLAG` (`%.10lg %.10lg %.10lg %d`). DEPTH is the program's "Z", HEIGHT its "Y". FLAG 0 = move, 1 = line from the previous point. The program's `eg.asc` has words after the four numbers on some lines.
- `.DEE`: 26-byte records: three big-endian IEEE doubles (same order), one big-endian uint16 flag. All 27 pairs in testdata agree to 1e-6.
- `.CML` (command list): big-endian 16-bit words. Word 0 = repeat count offered on load; then GEM key codes (scan<<8 | ascii: Right 4D00, Up 4800, Insert 5200, i 1769). STAIR.CML has one more word after the `i` (0F90), meaning unknown, maybe leftover memory.
- Not saved: cursor, centre, view, variables, block.
Reader: `tools/read_freedee.py`.
