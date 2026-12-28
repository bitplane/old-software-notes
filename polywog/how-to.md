# Starting the Amiga build for another session

PolyWog 1.94 ran on FS-UAE 3.2.35 with an A1200, Kickstart and Workbench 3.1, 2 MiB chip RAM and 8 MiB fast RAM. The installed program came from the checked-in original. `ReqToolsLib.lha` from [Aminet](https://aminet.net/package/util/libs/ReqToolsLib) supplies the tested `reqtools.library` v39.3. The archive SHA-256 is `2859744a8642f20fdfe843a41c5bdf487dfc8e440e31ccc633dbbc0539cc148b`. Keep that archive in the private work directory, or pass its path as the third argument below.

From the workshop root, run the following in a terminal using your own assigned free hidden display number in place of the example.

```sh
programs/polywog/new/notes/run-hidden.sh ~/tmp/oc-try-polywog 1068
```

The launcher creates a private Workbench and program copy on a first run. It mounts the working directory's `drawings/` as `Drawings:`. Copy files there before opening them. In the GUI, use the appropriate Project load item and a full name such as `Drawings:cube.nff`. A Workbench PAL 640 × 512 screen shows the entire toolbar, object list and console. The launcher uses Mesa software rendering on its Xvfb display, so FS-UAE may briefly show a software OpenGL notice while booting.

Save changes in the guest and stop the launcher by interrupting its terminal, or by creating a file named `stop` in its work directory. Remove that marker before starting again. The launcher shuts down only the FS-UAE and Xvfb processes it started.

The [guide](../guide.md) describes the full interface. For filming, a cube in Fake3D shows the basic vertex and polygon workflow. **Operations > Create Dual as new object** appends a second object to the list. Click that row to display it. **Subdivide Quads** is an easy visible transition and is required to get triangles from the cube into a POV-Ray export. The release's menus and comments call the product both “PolyWog” and “Polywog”. The title bar is “Polywog V1.94”.
