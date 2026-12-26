# Cascade DRAW tools

- `fat12.py IMAGE [OUTPUT_DIR]` lists DWG files on the root of the work floppy and optionally extracts them. Run it with Python 3 after DOSBox-X has exited.
- `cascade_draw.py --strict FILES...` reads the verified DWG records and checks the rest of the file for unknown trailing bytes. Use `--json` for decoded fields or `--png OUTPUT_DIR` for rough pictures. The PNG option needs Pillow and an existing output directory.
- `drive.py jig.recipe` sends the practice keystrokes through `ui.sh`. Start it at the Logon prompt of a private copy, with its authenticated hidden `DISPLAY` and `XAUTHORITY` set in the tool's environment. It uses a short hold and release for each key, and it can make screenshots under `shots/` with a `:shot` directive.
