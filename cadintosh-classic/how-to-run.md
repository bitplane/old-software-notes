# Running CADintosh 6.1.1 Classic

The August 2009 English release is a PowerPC Code Fragment Manager application. Its Finder type and creator are `APPL` and `Fcad`. The tested machine was Mac OS 9.0.4 in the browser port of SheepShaver. Use a private browser session and pack the application into a local Macintosh disk image. [Infinite Mac Mac OS 9.0.4](https://infinitemac.org/2000/Mac%20OS%209.0.4)

## Restore the media

1. Expand `cad611usclassic.sit`. StuffIt on Classic Mac OS preserves both forks and Finder metadata. For a Linux extraction use `unar -forks visible`. The visible `.rsrc` leaves produced by this command are **AppleDouble wrappers**. AppleDouble entry 2 contains the raw resource fork and entry 9 contains Finder info. The application must have both the 1,235,730-byte data fork and the 1,100,607-byte resource fork.
2. Copy the application and its companions into a private HFS image. A Linux option is the `machfs` package. With `machfs.File`, assign the extracted data to `data`, entry 2 to `rsrc`, and the first eight bytes of entry 9 to `type` and `creator`. Add the file to a `machfs.Volume`, set the volume’s `name` to a string, and write it with sufficient space and `bootable=False`.
3. Start the guest and drag the local HFS image onto the emulator canvas. Finder mounts it as a disk. Open the application, wait 15 seconds, and click **Try it**. Copy the PDFs and complete folders beside the application if using **Help > Open Users Guide**, **Open Introduction** or **Open Samples Folder**.
4. Save work to **Saved HD** or another writable disk. To transfer an output folder to the host, drag it to the **Uploads** folder in **The Outside World**. In this emulator this creates a local browser download with the data forks and AppleDouble metadata. Transfer a single folder to keep all its files together in the same ZIP. Quit CADintosh and use Finder **Special > Shut Down** when finished.

The native SheepShaver AppImage failed with “Cannot map Low Memory Globals” under the host's existing memory policy. QEMU mac99 found the OS 9 boot file on a partitioned image but stalled during OpenBIOS startup. The browser PowerPC emulator provided a working Classic environment. The downloadable HFS system image and the emulator are separate from the CADintosh distribution.

## Compatibility checks

- A new native drawing saved and reopened after quitting and relaunching CADintosh. The first input pair and its dimensions can be checked with **Graphic > Measure**.
- **Example.CAD** and **Draw.Documentation.CAD** from the supplied archive opened with native marker `02 52`. **Flansch.CAD** opened with marker `02 50` and prompted for a replacement font. Those are on-disk markers and do not establish the releases that wrote them.
- The release also reopened its DXF, HPGL, PICT and IGES exports. **Zoom all** can be necessary after an import. PICT appeared as a picture with the standard open options. The open filter also shows **STL, Selig, Eppler, Coordinates** and **CNO**.
- **Layer > Define**, **Layer > Filter** and **File > Open 2nd** were disabled in the trial. The trial did create, populate, close and reopen a symbol library through **Symbol > Management**. The shared V6 manual's registration notice for that dialog did not match this build.

## Native SheepShaver in the box (31 December 2026)

A SheepShaver built from source, with a New World ROM and a Mac OS 9 disk image, runs inside the box: start script, click and key script, and disk copy scripts are in the job's work folder `oc-cadintosh-classic-data` (`start.sh`, `act.sh`, `lib.sh`, `get.sh`, `split.py`). After quitting the program, shut the Mac down with Special > Shut Down, or Disk First Aid runs at the next start. Alt is Command, Super is Option, keypad Enter is Enter. `hfsutils` reads the disk image with both forks.
