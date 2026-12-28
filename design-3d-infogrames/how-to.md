# Running Design 3D in an emulator

## Release and disks

The workshop's two original ADFs have CRC-32 values `ae11abc0` and `e95c3baa`. They are the same bytes as the similarly named Amiga Museum pair. The boot reaches Workbench and the main application reaches its title, but the supplied executable rejected the attempted start and did not reach the editor on the floppy boot or on an A1200 directory setup. Its companion converter and TOOLS tutorial work independently. The separate Infogrames/HB Marketing disk is a recorded demonstration. [Amiga Museum application archive](https://amigamuseum.emu-france.info/Fichiers/ADF/Utilitaires-Applications/)

The Belgian Amiga Club's Bamiga Sector One part 34 has another program disk, CRC `c50f3e92`, and tools disk, `d119b6a7`. The program disk still asks for the printed-manual response, and the TOOLS disk has a damaged tutorial block. Part 18 contains a working pair. Search the list for **Design 3d v1.0.adf** and **Design 3d v1.0 d2.adf**. Both were downloaded as individual ZIP members. [Archive downloads and contents](https://www.amigaclub.be/projects/bs1)

| Part 18 file | CRC-32 | SHA-256 |
|---|---|---|
| Design 3d v1.0.adf | `839981bd` | `f7f27a86be3d8c8bdf34b88a3fbef1c350f2e97068808a6609de7b6654929042` |
| Design 3d v1.0 d2.adf | `f019f284` | `e95fc9f2c5fb7a97f4d6dbd0acb46a07532ac34c062d55da955f40870a9452ff` |

## Tested FS-UAE 3.2.35 configuration

Extract each disk to a separate directory with an ADF file utility or use the AmigaDOS copy procedure in the guide. Set up a bootable AmigaDOS / Workbench 3.1 volume. Assign the extracted files the Amiga labels **3D** and **TOOLS**, and attach a writable directory as **Work**. Mount a blank floppy as DF0 if you want its button in the file requesters to work without the system disk prompt.

```ini
amiga_model = A1200
chip_memory = 2048
fast_memory = 8192
cpu = 68020
kickstart_file = /path/to/kick31.rom
hard_drive_0 = /path/to/amigados-system
hard_drive_0_label = System
hard_drive_1 = /path/to/extracted-program
hard_drive_1_label = 3D
hard_drive_2 = /path/to/drawings
hard_drive_2_label = Work
hard_drive_3 = /path/to/extracted-tools
hard_drive_3_label = TOOLS
window_width = 1100
window_height = 880
fullscreen = 0
```

Use this startup in a dedicated copy of the boot volume, or the last two commands from its CLI. Run the program itself for the tested workflow.

```text
C:MakeDir RAM:T
C:Assign T: RAM:T
C:Stack 40000
CD 3D:
design
```

Choose 16 colors at the title screen. On the part 18 release accept its on-screen Return prompt. The editor should display four empty panes. Open an Object example from **TOOLS:** or a test drawing from **Work:**. If an initial right-menu operation misses, click **DRS** and try the menu again. On Linux headless FS-UAE, Xvfb with the Mesa EGL vendor and software OpenGL was used. No ROM, Workbench or original application binaries are included here.

For command-line checks, the official Amiga converters are `3D:c/DESIGN_ASC` and `3D:c/ASC_DESIGN`. Both worked when started from the 3.1 CLI with a 40000-byte stack, with 3D and TOOLS available. The editor also ran in A500 emulation under Kickstart 3.1 with 1 MiB chip RAM and 8 MiB fast RAM.

## Device output

The editor's plot code refers to `SER:` and the local `PLOTTER` profile. A loopback FS-UAE serial listener accepted the host connection, but the plot attempt in A1200 emulation did not produce a usable stream. One attempt reset the guest. Physical printing and plotting remain unverified. [FS-UAE serial port setup](https://fs-uae.net/docs/serial-port/)

## Animation recording

Recorded saves on the A1200 and A500 both created a visible opening ILBM, with outer FORM length `0x80000001` and no delta frames. A separate 36-frame turn script from a full-screen perspective in the A1200 had the same result. The test collection retains the four-pane attempt, with its opening frame decoded. The stock TOOLS animation has a normal ANIM length and delta frames.
