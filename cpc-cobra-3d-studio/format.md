# Files
- Disk: AMSDOS data format. .OBJ in user 1, .ANI in user 2, program in user 0.
- .OBJ: headerless ASCII (BASIC PRINT style), CR LF. Layout in guide.md. Reader: tools/obj3d.py; it reads all 16 supplied objects and our 3 files. Left-over bytes follow the data up to the record end.
- .ANI: AMSDOS header, type 2 (binary), load &8000; first byte or word looks like a count. Not decoded.
- tools/cpcbas.py lists the BASIC parts; tools/cpcdsk.py lists/extracts the disk. P1-P7 are machine code; P6.$$$ is a working copy of the object.

## Found while writing files

- The program stops with an error on a file that leaves no room for faces, even if the object has none.
- An object with 94 points loaded, but the program ran out of memory drawing it.
