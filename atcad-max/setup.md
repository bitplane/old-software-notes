# Running ATcad Max in FS-UAE

The working system was the workshop's private Workbench 3.1 copy with Kickstart 3.1 and
FS-UAE 3.2.35. It used an A1200 with 68020, 8 MiB fast RAM, 32 MiB Zorro III RAM,
JIT and 16 MiB UAEGFX. The author gives a recommendation of 16 MB system memory and a
fast CPU. Treat the setup below as a working configuration.

1. Copy `shared/amiga/emu-master/lite` to a private system drawer and give the guest a
   separate writable volume called `Work`. Extract the complete ATcad Max package there.
2. Install the UAEGFX pieces of [Picasso96 2.0](https://aminet.net/driver/video/Picasso96.lha)
   into the private Workbench. The session used `LIBS:Picasso96/rtg.library`,
   `LIBS:Picasso96/uaegfx.card` and `LIBS:Picasso96API.library`. Copy
   `Devs/Monitors/Picasso96` and its icon to `DEVS:Monitors/uaegfx` and `uaegfx.info`.
   Add `BOARDTYPE=uaegfx` as a tool type on that icon. In the private startup sequence,
   run `DEVS:Monitors/uaegfx` before `IPrefs`, unless Workbench already starts it.
3. Set FS-UAE `amiga_model = A1200`, `cpu = 68020`, `fast_memory = 8192`,
   `zorro_iii_memory = 32768`, `graphics_card = uaegfx`, `graphics_memory = 16`,
   `jit_compiler = 1` and `uae_cpu_speed = max`. Attach the two private directories as
   `System:` and `Work:`. `mouse_integration = 1` mapped host coordinates reliably in
   the RTG editor. The workshop used an authenticated Xvfb display and software Mesa.
   [FS-UAE graphics card setting](https://fs-uae.net/docs/3/options/graphics_card/).
4. Leave the editor on the shipped 1280 × 720 mode (`&h508e1000` in
   `aconfig/screen.ini`) and the printer on 1024 × 768 (`&h50051000` in
   `bconfig/screen.ini`). For a startup shortcut, place these commands in a guest script
   and use the Workbench **Execute a File** requester (Right Amiga+E) with `Execute`
   and the path to that script.

   ```text
   CD Work:ATcadMAX
   Assign ATcad: Work:ATcadMAX
   Execute CAD-Start
   ```

The first boot also ran the editor in the included PAL mode. With the emulator stopped,
copy `Config/Configs/PAL` over `aconfig/screen.ini` in the working copy, and apply the
printer's matching PAL preset if needed. The editor started on Kickstart 3.1 without
Picasso96 in that configuration. The first PAL viewport clipped the bottom and right
edge and used relative mouse motion. We switched to RTG for the recorded tests. FS-UAE
offers dedicated PAL viewport cropping in its auto zoom mode.
[FS-UAE zoom modes](https://fs-uae.net/docs/3/options/zoom/).

On this FS-UAE setup the extra files named `*.uaem` are guest-filesystem metadata.
The fixture set keeps the saved drawing data and omits those sidecars. ATcad's
`.info` files are standard Amiga Workbench project icons copied from its icon template.
The drawing bytes are independent of the icon and UAE metadata.

## IFF print capture

The printer's PAL screen worked with [VirtPrinters2](https://aminet.net/text/print/VirtPrinters2.lha),
by Garrick Meeker. The default RTG printer screen produced an empty IFF page on this
system. Copy the PAL preset from `Drucker/Configs/PAL` to `bconfig/screen.ini` in the
working copy. The editor can stay in RTG. Install `IFF_Printer` in `DEVS:Printers`,
create a writable directory and assign `Pages:` to it. In Workbench **Printer**, select
**IFF_Printer**. In **PrinterGfx**, use **Horizontal**, **Ignore** for Limits, **Color**,
and density **6** (240 × 240 dpi). Use the separate **Printer** utility, load the saved
file and choose **Projekt > Drucken**. Its driver writes a numbered `Page.00001`-style
file. A small black-and-white print at density 1 had broken edges and lost the blue
circle.

The utility includes the date and current filename in the raster. To put only the
basename on the page, run it in a private copy of the program directory with a copy
of the drawing in that directory. Give the utility the basename through its handoff
file, for example `Echo "plate-hole.atc" >RAM:Druck` followed by `Printer`.

## In the box (29 December 2026)

Job folder `~/work/atcad-max-data`. `amiga/` has `start.sh`, `stop.sh`, `drive.py` and
`amiga.fs-uae` from `programs/x-cad-designer/new/try/`, with the settings of step 3 above in the
`.fs-uae` file, `--hard_drive_1_label=Work`, a 1440x900 display and a 25 s wait. `amiga/sys` is
`shared/amiga/emu-master/lite` plus Picasso96 (from Aminet): `rtg.library`, `uaegfx.card`,
`Picasso96API.library`, and the `Picasso96` monitor renamed `DEVS:Monitors/uaegfx` (it worked with no
icon or tool type). No Workbench is needed: the startup-sequence ends `DEVS:Monitors/uaegfx`,
`IPrefs`, `CD Work:ATcadMAX`, `Assign ATcad: Work:ATcadMAX`, `Stack 20000`, `Execute CAD-Start`.
`Work:ATcadMAX` is `amiga/results/ATcadMAX` on the host.

`tools/drive.py SCRIPT` (copy it into the job folder) drives the editor on display 218, one step per
line: tool names, `p X Y`, `save NAME`, `open NAME`, `shot NAME`. Converters run when
`Echo "x.atc" >RAM:dxfout` + `DXF_Out` (or `RAM:plot` + `Plotter`, or `DXF_in`, `HPGL_In`) come before
`Execute CAD-Start` in the startup-sequence.
