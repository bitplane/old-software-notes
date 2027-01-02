# Old software notes

How to use old drawing and CAD programs, found out by running them. Each program has its own folder. The notes were written by AI agents while they learned a program, usually to make a tutorial film.

## Where things go

- **Usage guides** go in the docs of the Python package that reads the program's files: `docs/usage.md` in `pillow-prodraw`, `pillow-drawstudio` and `pillow-imagemaster`, and `docs/<program>.md` in `oldcad`, one page per CAD program.
- **This repo** has the raw notes, feature tables, film scripts and tools.

## CAD programs

Each program that `oldcad` supports gets all five:

1. **Reader:** its files open in `oldcad`.
2. **Plain test data:** drawings of ours that cover every kind of object.
3. **Guide:** a usage page in `oldcad/docs`.
4. **Showpiece:** a good drawing, made in the program. It is test data too, and `oldcad`'s own picture of it goes in the README's grid.
5. **Film:** the showpiece being drawn, on YouTube. The files saved while filming are the showpiece.

| Program | Reader | Plain test data | Guide | Showpiece | Film |
|---|---|---|---|---|---|
| [X-CAD 2000](x-cad-2000/) | 2D yes, 3D no | yes, 3D model not read yet | yes | wind pump | [YouTube](https://youtu.be/cnmJWEe4sgk) |
| [X-CAD Designer 1.0 (Amiga, 1989)](x-cad-designer/) | yes | yes | yes | stove bellows board | [YouTube](https://youtu.be/Q6SiQJpAi5E) |
| [DraftChoice 2.15](draftchoice/) | no, layout known | yes | yes | covered wagon | [YouTube](https://youtu.be/uxTnX42DiwM) |
| [ProtoCAD 3D 2.0](protocad-3d/) | no, layout known | yes | yes | chess pieces | [YouTube](https://youtu.be/i8P2f0zrrNc) |
| [DESI-III 6.03](desi-iii/) | no, layout known | yes | yes | stained glass window | [YouTube](https://youtu.be/Qlv81hBB9Co) |
| [NorthCAD-3D](northcad-3d/) | no, layout known | yes | yes | sailing boat | [YouTube](https://youtu.be/gBHtIS_sZrs) |
| [PC-Draft-CAD 3](pc-draft-cad/) | no, layout known | yes | yes | blacksmith's workshop | [YouTube](https://youtu.be/_kP7sEDUva4) |
| [ST-CAD 1.63](st-cad/) | no, layout known | yes | yes | oil lantern | [YouTube](https://youtu.be/vNAE1plgyaU) |
| [GammaCAD 3.00](gammacad/) | no, layout known | yes | yes | steam locomotive | [YouTube](https://youtu.be/6FanjAWBDG0) |
| [CadStd Lite](cadstd-lite/) | no, layout known | yes | yes | bicycle | [YouTube](https://youtu.be/dpI_GclaTEE) |
| [CAD Vantage 1.00](cad-vantage/) | no, layout known | yes | yes | pocket compass | [YouTube](https://youtu.be/XdqcH1w8A2Q) |
| [Home Plan Pro 5.2.19](home-plan-pro/) | no, layout known | yes | yes | small cabin | [YouTube](https://youtu.be/2ZYfomkj8w0) |
| [DesignCAD 3D MAX 12](designcad/) | no, layout mostly known | yes | yes | light tower | [YouTube](https://youtu.be/VlkwYFlq0cM) |
| [ArCon+ 5.04](arcon/) | no, layout mostly known | yes | yes | bakery with a flat above | [YouTube](https://youtu.be/wrbU9-x54cY) |
| [DesignWorkshop Lite 1.8](designworkshop/) | no, layout known | yes | yes | bird-watching hide on stilts | [YouTube](https://youtu.be/V8dBmPLzXt4) |
| [CADKEY Light 7](cadkey-light/) | no, layout known | yes | yes | bearing stand | [YouTube](https://youtu.be/Iavknt5-ZH4) |
| [Hullform 3.28A](hullform/) | no, layout known | yes | yes | rowing boat | [YouTube](https://youtu.be/FqC-2bWrkq8) |
| [T-Square 2.3 SS](t-square/) | no, layout known | yes | yes | belt drive for a saw | [YouTube](https://youtu.be/bOV2iTuy2Nc) |
| [OCAD 6](ocad/) | no, layout known | yes | yes | water pipes on a farm | [YouTube](https://youtu.be/tWQOlhhyFpw) |
| [SURFCAM 6.1 demo](surfcam/) | no, layout known | yes, by its converter; the demo's own files are scrambled | yes | ventilator cowl | [YouTube](https://youtu.be/w8w-7WdeeVw) |
| [IntroCAD 2.0](introcad/) | no, layout known | yes | yes | plan of a bedroom | [YouTube](https://youtu.be/hyQY8JpF2dQ) |
| [VariCAD 9 trial](varicad/) | no, layout known | yes | yes | hand crank of a winch | [YouTube](https://youtu.be/cB6jvU0GwMw) |
| [CC-SURVeyor 4](cc-surveyor/) | no, layout known | yes | yes | field divided by a fence | [YouTube](https://youtu.be/FXMhRgqF9Wo) |
| [Rad CAD 1.01](rad-cad/) | no, layout known | yes | yes | hand pump that moves | [YouTube](https://youtu.be/9otGx4am9uo) |
| [Cascade DRAW, 1990](cascade-draw/) | no, layout known | yes | yes | sliding shutter for a cellar vent | [YouTube](https://youtu.be/qA-jIjPx1nI) |
| [PD CADD 2.1A demo](pd-cadd/) | no, layout known | yes | yes | carrier for nursery pots | [YouTube](https://youtu.be/ZA2RA0zuupg) |
| [PC-CAD 3.31, PC-98](pc-cad/) | no, layout known | yes | yes | mask for darkroom test strips | [YouTube](https://youtu.be/aUi49-Jnvls) |
| [CADRE 1.02](cadre/) | no, layout known | yes | yes | shaking fan arm | [YouTube](https://youtu.be/3XvsEhCByls) |
| [PV Elite demo](pv-elite/) | no, layout known | yes | yes | column of a still | [YouTube](https://youtu.be/j4o9n_kHKkg) |
| [PrintCADD 3-D 1.09](printcadd-3d/) | no, layout known | yes | yes | brick bread oven | [YouTube](https://youtu.be/0ivcfxF6r3s) |
| [Jw_cad 2.22B for DOS](jw-cad/) | no, layout known | yes | yes | shadow on a vegetable bed | [YouTube](https://youtu.be/3sOZvQ0YaUk) |
| [FloorPlan 3D 7 trial](floorplan-3d/) | no, layout mostly known | yes, without the maker's shapes | yes | bathroom for a wheelchair | [YouTube](https://youtu.be/aNSv1XYG7Ik) |
| [MegaCAD Lt 1.5 (Polish)](megacad/) | no, layout known | yes | yes | bush for a worn gate hinge | [YouTube](https://youtu.be/GKwH8qj5-yE) |
| [Easy Draft 2.6](easy-draft/) | no, layout known | yes | yes | small stage in frames | [YouTube](https://youtu.be/wxTufrDfVWg) |
| [MTcad 2.22 (Japanese)](mtcad/) | no, layout known | yes | yes | boot wash for a dairy | [YouTube](https://youtu.be/YbvbGr_k_24) |
| [CAD/DRAW 1.11a](cad-draw/) | no, layout known | yes | yes | dripping faucet, cut open | [YouTube](https://youtu.be/NH4j5HUI-KE) |
| [FastCAD 32 demo (1998)](fastcad-32/) | no, layout known | yes | yes | orchard for a school | [YouTube](https://youtu.be/7Ca58qGflzM) |
| [TurboCAD 4 trial (1997)](turbocad-4/) | no, layout mostly known | yes | yes | bench around an old tree | [YouTube](https://youtu.be/PW2ZtOWNpQA) |
| [CAD-3D 1.0 (Atari ST)](cad-3d/) | no, layout known | yes | yes | knob for a pan lid | [YouTube](https://youtu.be/bAkKkO0KwIE) |
| [MaxonCAD 2.5 demo (Amiga)](maxoncad/) | no, layout known | can't save | yes | adapter ring for a motor | [YouTube](https://youtu.be/L9OHVemWsTE) |
| [Varkon 1.15 (Linux, 1997)](varkon/) | no, layout known | yes | yes | pantry shelves | [YouTube](https://youtu.be/lFJQtL3tFXE) |
| [CYCAS 2.08 (Linux, 2000)](cycas/) | no, layout known | yes | yes | small roof over a side door | [YouTube](https://youtu.be/iB2jnxDNlAU) |
| [STudent-CAD2 3.5d (Atari ST)](student-cad2/) | no, layout known | yes | yes | supper in a hall | [YouTube](https://youtu.be/EX0D-yDQAxI) |
| [3D Editor 2.16 (Acorn)](3d-editor/) | no, layout known | yes | yes | lampshade over a kitchen table | [YouTube](https://youtu.be/KJ1dDoxlnv4) |
| [KOMPAS-3D LT V8](kompas/) (Russian) | no, layout partly known | yes | yes | corner shoe for a greenhouse | [YouTube](https://youtu.be/jeNwwgVHx1M) |
| [PC-DOGS 3.1B (DOS, 1988)](pc-dogs/) | no, layout known | yes | yes | gear for a laundry mangle | [YouTube](https://youtu.be/3DVWZUerIjM) |
| [Sheet Lightning 3.60 (DOS)](sheet-lightning/) | no, layout known | yes | yes | watering can for seedlings | [YouTube](https://youtu.be/8z6gSWg9zPo) |
| [freeCAD 1](freecad-1/) (Windows, 2000, not today's FreeCAD) | no, layout known | yes | yes | garage door that must clear a car | [YouTube](https://youtu.be/O8s4tiRQOk0) |
| [MINOS 2.2 (Windows, 1998)](minos/) | no, layout known | yes | yes | bolted splice for a shed post | [YouTube](https://youtu.be/abU8v3Xx9Hc) |
| [SuperCAD (Atari ST, 1987)](supercad/) | no, layout known | yes | yes | beehive box with the right gaps | [YouTube](https://youtu.be/oC_jc2DpIug) |
| [Isoptikon 2.0 (Windows, 1999)](isoptikon/) | no, layout known | yes | yes | slot in the guard of a treadle machine | [YouTube](https://youtu.be/KuJp9fuO8kI) |
| [bCAD 1.00 (DOS, 1993)](bcad/) | no, layout known | yes | yes | ladder bracket | [YouTube](https://youtu.be/jcC37YW7pcA) |
| [ST CAD 1.2 by Yaron Kidron](st-cad-kidron/) (Atari ST, not ST-CAD) | no, layout known | yes | yes | | none planned, too small |
| [DANCAD3D 2.5G](dancad3d/) | no, layout known | yes | yes | gate on a slope | [YouTube](https://youtu.be/C0xJafnhpQM) |

Next in line, all able to save: Cascade DRAW and PD CADD. EasyCab Pro 5.0 (kitchen cabinets) is prepared but not started, as its 30-day trial begins at the first start. The demos of EasyCAD and Generic CADD 6 can't save, so they'd give a guide and a film, but no test data. The shared drawing model has to be reviewed before more readers are written, and `oldcad` stays private until there is something to show.

## Drawing programs

| Program | Guide | Film |
|---|---|---|
| [Professional Draw 3](professional-draw/) | short, in `pillow-prodraw` | [YouTube](https://youtu.be/uVoIl3bo5z4) |
| [DrawStudio Lite 2.0](drawstudio/) | in `pillow-drawstudio` | [YouTube](https://youtu.be/i_8etHcvJrQ) |
| [Imagemaster R/t 1.60](imagemaster/) | in `pillow-imagemaster` | [YouTube](https://youtu.be/RNxZatjfOiI) |
| [Aegis DRAW Plus 2.01 (Amiga)](aegis-draw-plus/) | no, layout known | yes | yes | wall rack for garden rakes | [YouTube](https://youtu.be/BjrE7y0JXPg) |
| [Generic CADD 6.0 (DOS, 1992)](generic-cadd/) | no, layout known | yes | yes | drill jig for drawer pulls | [YouTube](https://youtu.be/bSNtnimwfZY) |
| [mCAD 1.2.5 (Amiga, 1987)](mcad-amiga/) | no, layout known | yes | yes | tail vane for a windmill | [YouTube](https://youtu.be/1WO-fRiTEkY) |
| [ATcad Max 3.35 (Amiga)](atcad-max/) | no, layout known | yes | yes | six-spoke wheel for a garden cart | [YouTube](https://youtu.be/S_Zr5NF5T4s) |
| [CYCAS 1.78 (Amiga)](cycas-amiga/) | no, layout known | yes | yes | pump shed that a tank has to come out of | [YouTube](https://youtu.be/wXCHfSDPdcI) |
| [Home Builders CAD 2.0 (Amiga, 1990)](home-builders-cad/) | no, layout known | yes | yes | farm stand | [YouTube](https://youtu.be/lsVPZ8eQVL4) |
| [GFA-DRAFT plus 3.13 (Atari ST, 1988)](gfa-draft/) | no, layout known | yes | yes | new front for a nest box | [YouTube](https://youtu.be/ACHqOUPJWEk) |
| [XTrkCad 1.1.2 (Windows 3.1, 1997)](xtrkcad/) | no, layout known | yes | yes | runaround track at a creamery | [YouTube](https://youtu.be/H-GPo90IFI8) |
| [MetalMan 2.0 evaluation (Windows, 1996)](metalman/) | no, layout known | can't save | yes | chute for a seed cleaner | [YouTube](https://youtu.be/S-IOJylAJNo) |
| [Visual CADD 2.04 (Windows, 1998)](visual-cadd/) | no, layout known | yes | yes | dial plate for a grain mill | [YouTube](https://youtu.be/Nil2WGIDmaE) |
| [EasyCab Pro 5.0 (Windows, 1999)](easycab/) | no, layout known | yes | yes | two cabinets under a packing counter | [YouTube](https://youtu.be/MC-8ruc8kis) |
| [IBM CAD/3SX 3.0.1 (DOS, 1993)](ibm-cad/) | no, layout known | yes | yes | boot jack | [YouTube](https://youtu.be/QldLBY7S82o) |
| [UltraDesign 1.0 (Amiga, 1990)](ultradesign/) | no, layout known | yes | yes | seed metering slide | [YouTube](https://youtu.be/OhGEZmkNFRg) |
| [Thinking2D 3.0 (Windows, 2000)](thinking2d/) | no, layout known | yes | yes | tin panel for a pie safe | [YouTube](https://youtu.be/pawX_s_XZ5s) |
| [JIL2D 1b (Atari ST, 1988)](jil2d/) | no, layout known | yes | yes | wrench for a feed grinder | [YouTube](https://youtu.be/hHLaEU78WNg) |
| [Aegis DRAW 2000 1.00 (Amiga, 1988)](aegis-draw-2000/) | no, layout known | yes | yes | lid for a sap bucket | [YouTube](https://youtu.be/oav3hTVTtYU) |
| [GFX-CAD 3.2 (Amiga, 1992)](gfx-cad/) | X-CAD's format | no, needs its hardware key | yes | barn door roller guide, planned | needs the key |
| [DeltaCad 2.4 (Windows, 1997)](deltacad/) | no, layout known | yes | yes | a boat shuttle for a hand loom | [YouTube](https://youtu.be/XYRnHeteWmY) |
| [DynamicCAD Rev 2.10 (Amiga, 1986)](dynamiccad/) | no, layout known | yes | yes | a faceplate for a letter box | [YouTube](https://youtu.be/hhctyXMCUD8) |
| [JustCad 4.00 (Windows 95, 2001)](justcad/) | no, layout known | yes | yes | a winder for a mason's line | [YouTube](https://youtu.be/ZuSAIxycKJk) |
| [SunsetCAD 1.00 (Windows 3.1, 1992)](sunsetcad/) | no, layout known | yes | yes | a drain board for a cider press | [YouTube](https://youtu.be/Tn3WsdcVh68) |
| [DynaCADD 2.04 (Amiga, 1993)](dynacadd-amiga/) | no, layout known | yes | yes | a cradle for a cream can | [YouTube](https://youtu.be/dLnAq_1Qs4Y) |
| [EasyCAD 4.50 (Windows 3.1, 1996)](easycad/) | no, layout known | yes | yes | a gasket for a cistern | [YouTube](https://youtu.be/m-dNv5JtKKQ) |
| [Claris CAD 2.0v3 (Macintosh, 1991)](claris-cad/) | no, layout known | yes | yes | a screen for drying seeds | [YouTube](https://youtu.be/PtBnGgVp2eU) |
| [CNC-CAD-CAM 3 (DOS, 1995)](cnc-cad-cam-3/) | no, layout known | yes | yes | the blade of a canoe paddle | [YouTube](https://youtu.be/OYwrYMm1Mro) |
| [FelixCAD 5 LT (Windows, 2011)](felixcad/) | no, layout known | yes | yes | a trough cover in two halves | [YouTube](https://youtu.be/INhLnaFK4Zw) |
| [Softree Terrain Tools 3.11 (Windows 3.1, 2000)](softree-terrain-tools/) | no, layout known | yes | yes | a ditch beside a farm lane | [YouTube](https://youtu.be/oPyiCg-VgJg) |
| [AutoSketch 5.01 (Windows 95, 1998)](autosketch/) | no, layout known | yes | yes | a hanging sign for a harness shop | [YouTube](https://youtu.be/faldx2CGGdo) |
| [3D Home Architect 1.1 (Windows 3.1, 1993)](3d-home-architect/) | no, layout known | yes | yes | a summer kitchen | [YouTube](https://youtu.be/gq0DYe_DwiY) |
| [PatternMaker 7.5 (Windows, 2016)](patternmaker/) | no, layout known | yes | yes | a seed pocket for an apron | [YouTube](https://youtu.be/krLrY3s0xHY) |
| [MagnifiCAD 1.2 (Amiga, 1996)](magnificad/) | no, layout known | yes | yes | a board for two washhouse thermometers | [YouTube](https://youtu.be/823IKB-b2Ns) |
| [Drafix Windows CAD 1.00 (Windows, 1989)](drafix/) | no, layout known | yes | yes | a mud scraper that lifts out of a doorstep | [YouTube](https://youtu.be/3AD9FIg71Kc) |
| [Floorplan Construction Set 2.0 (Amiga, 1990)](floorplan-construction-amiga/) | no, layout known | yes | yes | a lending library in an old depot | [YouTube](https://youtu.be/RRu7stanJTM) |
| [PolyWog 1.94 (Amiga, 1995)](polywog/) | no, layout known | yes | yes | a wire cloche for a seed bed | [YouTube](https://youtu.be/0kqiKOjPWzY) |
| [Sailcut CAD 1.2.4 (Linux, 2006)](sailcut-cad/) | no, layout known | yes | yes | the mainsail of a pond skiff | [YouTube](https://youtu.be/oKBjipdOUek) |
| [WinRail 5.0 (Windows, 2001)](winrail/) | no, layout known | yes | yes | a railway bridge over a farm lane | [YouTube](https://youtu.be/IkpQHWCNX7U) |
| [Design 3D 1.0 (Amiga, 1988)](design-3d-infogrames/) | no, layout known | yes | yes | two ramps for a loading bay | [YouTube](https://youtu.be/slq240-ggqA) |
| [Supercharged Easy-Draw 2.26 (Atari ST, 1988)](easy-draw-atari/) | no, layout known | yes | yes | a label for an egg carton | [YouTube](https://youtu.be/enT0FhOSJkY) |
| [CADintosh 6.1.1 (Classic Mac OS, 2009)](cadintosh-classic/) | no, layout known | yes | yes | a scorekeeper for a horseshoe game | [YouTube](https://youtu.be/b0GRqqUITPk) |
| [Plans 3D 3.1 Demo (Amiga, 1994)](plans-3d/) | no, layout known | no | yes | a footbridge for a garden | [YouTube](https://youtu.be/j82Qf6sq448) |
| [Dizzy (DOS, 1994)](dizzy-road/) | no, layout known | yes | yes | a lane around a springhouse | [YouTube](https://youtu.be/l5rc9qcWppg) |
| [DeedPlot 0.53 (DOS, 1995)](deedplot/) | no, layout known | yes | yes | the fence of a mill yard | [YouTube](https://youtu.be/_H-oe-j_E8Q) |
| [QuikGrid 3.1 and 5.4 (Windows, 1996 and 2009)](quikgrid/) | no, layout known | yes | yes | a clay pit with two hollows | [YouTube](https://youtu.be/Cu8xkSo-8qU) |
| [Valentina 0.3.3 (Linux, 2015)](valentina/) | no, layout known | yes | yes | a cover for a sleeve board | [YouTube](https://youtu.be/dCDoN4l6dYI) |
| [Quilt-Pro 1.0 (Windows 3.1, 1994)](quilt-pro/) | no, layout known | yes | yes | a pinwheel lap quilt | [YouTube](https://youtu.be/G0dsXNnV9A4) |
| [CADTERNS 5.0 (Windows, 2006)](cadterns/) | no, layout known | no | yes | a recital skirt for an organist | [YouTube](https://youtu.be/xSk4BXISQjk) |
| [PCQuilt for Windows 1.0 demo (Windows 3.1, 1997)](pc-quilt/) | no, layout known | no | yes | a wall quilt with nine apples | [YouTube](https://youtu.be/CunadqPTWTs) |
| [Wild Things! 1.0 (Windows, 2003)](wild-things/) | no, layout known | yes | yes | a clothesline apron with a bellows pocket | [YouTube](https://youtu.be/1v2yV8_HHHs) |
| [Garment Designer 2.1.2 demo (Windows, 2006)](garment-designer/) | no, layout known | measurements only | yes | a pullover for a seed store | [YouTube](https://youtu.be/R2mPJ_7P6FQ) |
| [PatternMaster Boutique 2.2 demo (Windows, 2002)](patternmaster-boutique/) | no, layout known | design sheet DXF only | yes | a hooded rain cape | [YouTube](https://youtu.be/DkRaruMQ2uM) |
| [Personal Patterns 4 Deluxe demo (Windows, 1999)](personal-patterns/) | no, layout known | yes | yes | a potter's work blouse | [YouTube](https://youtu.be/bqVYsm2z4y4) |
| [VersaCAD Design 5.3 (DOS, 1988)](versacad/) | no, layout known | yes | yes | a face board for an old shop clock | [YouTube](https://youtu.be/dfVsVktoopc) |
| [Dress Shop 4 Lite (Windows, 2001)](dress-shop-4/) | no, layout known | measurements only | yes | a market-stall vest | [YouTube](https://youtu.be/qkjWH6YOMeU) |
| [My Pattern Designer 1.05 demo (Windows, 2006)](my-pattern-designer/) | no, layout known | measurements only | yes | a work-trouser fitting pattern | [YouTube](https://youtu.be/790FGJxKJbc) |
| [BeckerCAD ST US-1.29 and 1.2 (Atari ST, 1989)](beckercad-st/) | no, layout known | yes | yes | a butter print | [YouTube](https://youtu.be/2RXwYY3KIHI) |
| [LandScape 1.0 (Amiga, 1991)](landscape-amiga/) | no, layout known | yes | yes | a front yard | [YouTube](https://youtu.be/BclGhEaOj0w) |
| [Campus Draft and ZZ-Draft 1.0 (Atari ST, 1988)](campus-draft-atari/) | no, layout known | yes | yes | a head gate hand wheel | [YouTube](https://youtu.be/3TcLZ8g6ku4) |
| [Professional Power CADD 6.5 (DOS, 1992)](power-cadd/) | no, layout known | yes | yes | a hand wheel for an irrigation headgate | [YouTube](https://youtu.be/e8MRYUYtOQk) |
| [Drafix 1.00 (Atari ST, 1988)](drafix-atari/) | no, layout known | yes | yes | a chain guard for a delivery bicycle | [YouTube](https://youtu.be/d8RnEPWeYrs) |
| [Key CAD Complete 6.0 (DOS, 1993)](keycad/) | no, layout known | yes | yes | a sundial plate | [YouTube](https://youtu.be/5WxAqhi_GxQ) |
| [TerrainMap 2.0 (Windows 95, 1996)](terrainmap/) | no, layout known | yes | yes | a stock tank site on a knoll | [YouTube](https://youtu.be/Cbe8cyqOkgM) |
| [FloorPlan Plus for Windows 2.0 (Windows 3.1, 1995)](floorplan-plus/) | no, layout known | yes | yes | a seed packing room | [YouTube](https://youtu.be/ltiieOdtalY) |
| [3D Landscape 1.0 (Windows 3.1, 1994)](landscape-3d-btw/) | no, layout known | yes | yes | a shade tree for the supper table | [YouTube](https://youtu.be/dQSL9_KIDQ4) |
| [Autodesk Landscape 2 (DOS, 1993)](autodesk-landscape/) | no, layout known | yes | yes | sun deck and a privacy fence | not uploaded yet |
| [Technobox CAD4 bhv Edition 4.1 (Windows 3.1, 1996)](technobox-cad4-win/) | no, layout known | yes | yes | a bell crank | [YouTube](https://youtu.be/wnuXq5DlXSs) |
| [MicroCAD 2.0 (DOS, 1992)](micro-cad/) | no, layout known | yes | yes | a rack for stove wood | [YouTube](https://youtu.be/ALeB7EV9_BI) |
| [EPANET 2.00.12 (Windows, 2008)](epanet-2/) | no, layout known | yes | yes | which water pipe to dig up | [YouTube](https://youtu.be/z13M36YOmKA) |
| [MiniDraft 1.10 (Atari ST, 1992)](minidraft-atari/) | no, layout known | yes | yes | a brick smokehouse front | [YouTube](https://youtu.be/tVHOCoH9RTU) |
| [SolveSpace 2.0 (Windows, 2013)](solvespace-2/) | no, layout known | yes | yes | a grindstone axle block | [YouTube](https://youtu.be/5ha8DVeEZxo) |
| [Easymodel 2.1 (Windows 95, 2000)](easymodel/) | no, layout known | yes | yes | a ring stacking toy | [YouTube](https://youtu.be/B9t4HXKaBdk) |
| [Fast Plans 6.1 (Windows, 2000)](fast-plans/) | no, layout known | yes | yes | a bunkhouse for sheep shearers | [YouTube](https://youtu.be/feBHD5Kt68Y) |
| [FelixCAD 3.1b (Windows 95, 1997)](felixcad-31b/) | no, layout known | yes | yes | a water wheel | [YouTube](https://youtu.be/vTCTQL1Jiv4) |
| [Free_Dee (Atari ST, 1989)](free-dee-atari/) | no, layout known | yes | yes | a winding stair for a choir loft | [YouTube](https://youtu.be/HfGtz-zzwpw) |
| [Sétra Piste 5 (Windows, 2004)](setra-piste/) | no, layout known | yes | yes | a blind hilltop cut off a farm road | [YouTube](https://youtu.be/0frcDKs0r1U) |
| [Malz++Kassner CAD 4.5 Economy (Windows, 1997)](malz-kassner-cad-45/) | no, layout known | yes | yes | a branding iron for apple crates | [YouTube](https://youtu.be/raW9QM3P7DI) |
| [MultiCAD 1.30 (Atari ST, 1995)](multicad-atari/) | no, layout known | yes | yes | a feed-store checkerboard | [YouTube](https://youtu.be/zC20DJAwm5s) |
| [T-CAD-Y (Atari ST, 1990)](t-cad-y-atari/) | no, layout known | yes | yes | a brick orchard wall with an arched door | [YouTube](https://youtu.be/MuRZb3FgsV8) |
| [Cyber Studio CAD-3D 2.02 (Atari ST, 1987)](cyber-studio-atari/) | no, layout known | yes | yes | a three-legged milking stool | [YouTube](https://youtu.be/cFfheUNaIVo) |
| [First CADD 1.0 (Atari ST, 1985)](first-cadd-atari/) | no, layout known | yes | yes | a porch rail | [YouTube](https://youtu.be/Xk8_iCO_CkY) |
| [QCad 1.4.7 (Linux, 2001)](qcad-1/) | no, layout known | yes | yes | a pair of ice tongs | [YouTube](https://youtu.be/zeMN2jSPQy8) |
| [TurboDraw (DOS, 1990)](turbodraw/) | no, layout known | yes | yes | a hand sled side | [YouTube](https://youtu.be/1vijqAEjnTg) |
| [ARCADE 1.2 (Atari ST, 1992)](arcade-atari/) | no, layout known | yes | yes | a shop wiring plan | [YouTube](https://youtu.be/WUtwMtxlCmM) |
| [Home Design 3D 2.0 (Windows 3.1, 1995)](home-design-3d/) | no, layout known | no | yes | a bicycle repair shed | [YouTube](https://youtu.be/kDZ46FX_F7I) |
| [Master CAD 1.00 (Atari ST, 1987)](master-cad/) | no, layout known | yes | yes | a ferry landing shelter | [YouTube](https://youtu.be/PBkhLtAL9qI) |
| [VU-3D (ZX Spectrum, 1982)](zx-vu-3d/) | no, layout known | yes | yes | a porch dinner bell | [YouTube](https://youtu.be/zDIdUSKSZuA) |
| [GeoCAD 1.0 (Atari ST, 1995)](geocad-atari/) | no, layout known | yes | yes | a map of the north of Ireland | [YouTube](https://youtu.be/VskH8_IRapI) |
| [RoadEng 3.138 (Windows 3.1, 2002)](roadeng-early/) | no, layout known | yes | yes | a culvert under a haul road | [YouTube](https://youtu.be/Ybb_LMH3Y6A) |
| [Spectrum C.A.D. (ZX Spectrum, 1984)](zx-spectrum-cad/) | no, layout known | yes | yes | a dog house | [YouTube](https://youtu.be/iXzYhsSw44g) |
| [Campus CAD 1.2a (Atari ST, about 1987)](campus-cad-12es/) | no, layout known | yes | yes | a guitar top | [YouTube](https://youtu.be/l-5c9IH0MTA) |
| [3D-Dreh (Amstrad CPC, 1986)](cpc-3d-dreh/) | no, layout known | yes | yes | a bird feeder | [YouTube](https://youtu.be/65uhObTyE7c) |
| [3D Mini-Painter (Amstrad CPC, 1989)](cpc-3d-mini-painter/) | no, layout known | yes | yes | a pulpit sand glass | [YouTube](https://youtu.be/BDx2CEqu6Qc) |
| [Model Universe (Amstrad CPC, 1986)](cpc-model-universe/) | no, layout known | yes | yes | a bandstand | [YouTube](https://youtu.be/Z8chuf-5hs4) |
| [Tau Meta Tau Physica (Python, 2015)](tmtp/) | no, layout known | yes | yes | not yet | not yet |
| [CAD 3D by DIMensionNEW (Amstrad CPC, 1986)](cpc-cad-3d/) | no, layout known | yes | yes | a chapel steeple | [YouTube](https://youtu.be/cootFMaUyJ4) |
| [Volumes (Amstrad CPC 464, 1986)](cpc-volumes/) | no, layout known | yes | yes | a ninepin | [YouTube](https://youtu.be/yENIOqxKckA) |
| [Hi-Eddi Plus (Commodore 64, 1985)](hi-eddi-plus/) | no, layout known | yes | yes | a garden windmill | [YouTube](https://youtu.be/sP5XrWcpBWo) |
| [PageRender3D 1.0 (Amiga, 1989)](pagerender-3d/) | no, layout known | yes | yes | a concrete flower urn | [YouTube](https://youtu.be/upxJvNvE5YE) |
| [AGeo-CAD 0.78b (Amiga, 2000)](ageo-cad/) | no, layout known | yes | yes | a knob for a wind charger | [YouTube](https://youtu.be/_PgCzorsvKo) |
| [CAD GEM (Commodore 64, 1985)](cad-gem-c64/) | no, layout known | yes | yes | a tool tote for fence mending | [YouTube](https://youtu.be/PjgSqolLYyk) |
| [3D Studio by Cobra Soft (Amstrad CPC, 1987)](cpc-cobra-3d-studio/) | no, layout known | yes | yes | a two-step plant stand | [YouTube](https://youtu.be/KpHG_vpgrKU) |
| [Flexidraw 5.5 (Commodore 64, 1987)](flexidraw-c64/) | no, layout known | yes | yes | a blueberry sign | [YouTube](https://youtu.be/9UXVbfnHUz4) |
| [ZPCAD 1.00 (Atari ST, 1990)](zpcad-atari/) | no, layout known | yes | yes | a milk-pail yoke | [YouTube](https://youtu.be/frlETo4erTI) |
| [The CAD System 3.0D (Commodore 64, 1984)](cad-system-c64/) | no, layout known | yes | yes | a barn light switched from two doors | [YouTube](https://youtu.be/jWBin06OFBA) |
| [Elite Software Drawing Board 6.01 (Windows, 2011)](elite-drawing-board/) | no, layout known | yes | yes | a deer camp duct plan | [YouTube](https://youtu.be/7pVYV8mzqeU) |
| [Pythagoras 10.21 demo (Windows, 2004)](pythagoras-cad/) | no, layout known | no | yes | netting for a washed-out bank | [YouTube](https://youtu.be/5KF-a1R_s_U) |
| [AllyCAD 3.6 Freeware (Windows, 2008)](allycad/) | no, layout known | yes | yes | a school bus loop | [YouTube](https://youtu.be/wwsrkT6UluU) |
| [Vectoria 3D 1.2 (Amstrad CPC 6128, 1987)](cpc-vectoria-3d/) | no, layout known | yes | yes | a birdbath for a potter | [YouTube](https://youtu.be/qMlqejvaXns) |
| [Inquire Design 2.05 (Windows, 1999)](inquire-design/) | no, layout known | yes | yes | a gatepost knob | [YouTube](https://youtu.be/4E3dA93cHPs) |
| [Real 3D 1.3 demo (Amiga, 1990)](real-3d/) | no, layout known | no | yes | a wooden toy engine | [YouTube](https://youtu.be/JFux131pXfs) |
| [A9CAD 2.2.1 (Windows, 2005)](a9cad/) | no, layout known | yes | yes | a bell rope guide plate | [YouTube](https://youtu.be/w0FYAwuII8s) |
| [AMX 3D Zicon 1.1 (Amstrad CPC, 1986)](cpc-amx-3d-zicon/) | no, layout known | yes | yes | a rooftop Christmas barn | [YouTube](https://youtu.be/02fLrrjA84E) |
| [Cyber Sculpt 1.0 (Atari ST, 1988)](cyber-sculpt-atari/) | no, layout known | yes | yes | a teal decoy | [YouTube](https://youtu.be/Pwd0X7CV7VA) |
| [geoPaint 2.0 (Commodore 64, 1988)](geopaint-c64/) | no, layout known | yes | yes | a wanted poster for a raccoon | [YouTube](https://youtu.be/zz6crEnTOzs) |
| [3D Graphics Drawing Board (Commodore 64, 1985)](3d-graphics-drawing-board-c64/) | no, layout known | yes | yes | a roofed yard well | [YouTube](https://youtu.be/rRUQ2U9TUpE) |
| [ARKEY CAD 1.30 demo (Atari ST, 1987)](arkey-atari/) | no, layout known | yes | yes | a three-step mounting block | [YouTube](https://youtu.be/wtEilvh5CJo) |
| [CAD 64 by Orpheus (Commodore 64, 1985)](cad-64-orpheus/) | no, layout known | yes | yes | a wedding cake | [YouTube](https://youtu.be/w8S0a-mg4Ks) |
| [CAD-M (Commodore 64, 1989)](cad-m-c64/) | no, layout known | yes | yes | a water tank on legs | [YouTube](https://youtu.be/78gudwnDNbA) |
| [DR Draw 1.0.1 (Amstrad CPC 6128, 1985)](cpc-dr-draw/) | no, layout known | yes | yes | a crop rotation chart | [YouTube](https://youtu.be/c8gI34LfVTQ) |
| [DynaCADD 2.04 (Atari ST, 1993)](dynacadd-atari/) | no, layout known | yes | yes | a bell for a ferry landing | [YouTube](https://youtu.be/_ZlZUo4t-Qg) |
| [ESCAD A.63 (Atari ST, 1994)](escad-atari/) | no, layout known | yes | yes | a flat key for a pump house | [YouTube](https://youtu.be/PRAgdPq0jJ0) |
| [GFA-DRAFT plus 1.5E (Atari ST, 1987)](gfa-draft-plus-15e/) | no, layout known | yes | yes | a wheelbarrow | [YouTube](https://youtu.be/p_Rjgxcd7NA) |
| [Malz++Kassner CAD 5 (Windows, 2001)](malz-kassner-cad-5/) | no, layout known | no | yes | not yet | not yet |
| [myHouse 9 demo (Windows, 2008)](myhouse/) | no, layout known | no | yes | a house for a teacher | [YouTube](https://youtu.be/sJTnGFYGoWw) |
| [ProCAD+ 1.08 evaluation copy (RISC OS)](procad-plus/) | no, layout known | no | yes | a ball diamond | [YouTube](https://youtu.be/GtanMRjYFm8) |
| [Richpeace Garment CAD 8.0 (Windows, 2017)](richpeace-garment-cad/) | no, layout known | yes | yes | a canvas tool roll | [YouTube](https://youtu.be/YRqFE9Aa7fU) |
| [Sierra LandDesigner 3D 7.0 (Windows, 2000)](sierra-landdesigner/) | no, layout known | yes | yes | a nursery yard | [YouTube](https://youtu.be/GDJhCcw0s-Q) |
| [Technobox Drafter light 2.0 (Atari ST, 1990)](technobox-drafter-atari/) | no, layout known | yes | yes | a meat chopper plate | [YouTube](https://youtu.be/oAyLftnkKdg) |
| [CoCreate OneSpace Drafting (ME10) 11.00 (Windows, 2002)](cocreate-drafting/) | no, layout known | yes | yes | a school bell clapper | [YouTube](https://youtu.be/THedYDqEh9Q) |
| [Imagine 4.0 (Amiga, 1995)](imagine-amiga/) | no, layout known | yes | yes | a pie-contest trophy | [YouTube](https://youtu.be/PEqngKi9T38) |
| [MiniCAD 7 demo (Windows, 1997)](minicad/) | no, layout known | no | yes | a school bus shelter | [YouTube](https://youtu.be/21stt6N_fxM) |
| [Trimble Terramodel 10.60 (Windows, 2008)](terramodel/) | no, layout known | yes | yes | a gravel stockpile | [YouTube](https://youtu.be/YqhNl0lU4b4) |
| [C.A.O. by Loriciels (Amstrad CPC, 1986)](cpc-cao-loriciels/) | no, layout known | yes | yes | a covered firewood rack | [YouTube](https://youtu.be/LYzmtU84ots) |
| [Giga-CAD 1.0 (Commodore 64, 1986)](giga-cad/) | no, layout known | yes | yes | a rain-gauge funnel | [YouTube](https://youtu.be/glrmtEqBr3U) |
| [GIGA-CAD Plus (Commodore 64, 1986)](giga-cad-plus/) | no, layout known | yes | yes | a water stand for an old dog | [YouTube](https://youtu.be/h5veHHZed-E) |
| [INPUT-CAD V4 (Commodore 64, 1986)](input-cad-c64/) | no, layout known | yes | yes | a coffee line from house to barn | [YouTube](https://youtu.be/j62tr91a3MA) |
| [tbxCAD 2.23 demo (Atari ST, 1993)](tbxcad-atari/) | no, layout known | no | yes | a blanket chest key | [YouTube](https://youtu.be/egDHRL6HfkI) |
| [CAD System C+4 (Commodore Plus/4, 1980s)](cad-system-plus4/) | no, layout known | yes | yes | a picnic table | [YouTube](https://youtu.be/841pknyvLiY) |
| [Knitwear Designer (BBC Micro, 1987)](knitwear-designer-bbc/) | no, layout known | yes | yes | a raglan work sweater | [YouTube](https://youtu.be/wYaI2kAQ80o) |
| [LayOut 4.0 (DOS, 1993)](layout-dos/) | no, layout known | yes | yes | a farm shop plan and inventory | [YouTube](https://youtu.be/qeUZEzKBDf8) |
| [Draw4D-Pro 1.0 (Amiga, 1991)](draw4d-pro/) | no, layout known | yes | yes | a toy train engine | [YouTube](https://youtu.be/hDO8zuYdZBo) |
| [GFA-Draft 2.0, French version (Atari ST, 1986)](gfa-draft-20-fr/) | no, layout known | yes | yes | not yet | not yet |
| [Home Plan 3.1 (DOS, 1997)](home-plan-dos/) | no, layout known | yes | yes | a new house for an old river scow | [YouTube](https://youtu.be/tZpPrT0dkaE) |
| [Anim8or 0.9 (Windows, 2005)](anim8or/) | no, layout known | yes | yes | a mailbox flag | [YouTube](https://youtu.be/C4i84p1bWtw) |
| [Cad Master 1.9 (TI-99/4A, year unknown)](cad-master-ti99/) | no, layout known | yes | yes | a ride-on engine drawn around old wheels | [YouTube](https://youtu.be/bCLJU4jujSQ) |
| [TigerCad 1.004 (Windows, 2003)](tigercad/) | no, layout known | yes | yes | a canning funnel shelf | [YouTube](https://youtu.be/oRbTUoxDZaY) |
| [Design Your Own Home: Interiors (Apple IIGS, 1989)](design-your-own-home-interiors/) | no, layout known | yes | yes | a parlor for a grand piano | [YouTube](https://youtu.be/Kwhx_ZEHl7o) |
| [Design Your Own Home: Landscape (Apple IIGS, 1990)](design-your-own-home-landscape/) | no, layout known | yes | yes | where to plant an oak | [YouTube](https://youtu.be/lsYIj6H7OmM) |
| [3D-Zeichnen (Atari ST, 1986)](3d-zeichnen-atari/) | no, layout known | yes | yes | two marks to row home by | [YouTube](https://youtu.be/xCqwK09AI3s) |
| [Active Dimensions 3 v2.2 (Windows, 2000)](active-dimensions-3/) | no, layout known | yes | yes | a darning mushroom | [YouTube](https://youtu.be/wRPZPcYU43A) |
| [AI-CAD 1.13 (PC-98 DOS, 1995)](ai-cad/) | no, layout known | yes | yes | an old mill ring | [YouTube](https://youtu.be/WPqykDoY0tM) |
| [ArchiCAD 5.0 demo, Polish (Windows, 1997)](archicad-5-demo/) | no, layout known | no | yes | a covered bridge for a hay wagon | [YouTube](https://youtu.be/vF4d5szeKzI) |
| [ArchiCAD 6.0 R2 demo (Windows, 1998)](archicad-6-demo/) | no, layout known | no | yes | a honey house | [YouTube](https://youtu.be/ldXQEAFz848) |
| [Athena II 1.80 (Atari ST, 1987)](athena-ii/) | no, layout known | yes | yes | a trout weather vane | [YouTube](https://youtu.be/-5rnuYYp9-A) |
| [BobCAD-CAM 16 demo (Windows 3.1, 1997)](bobcad/) | no, layout known | no | yes | a fish-shaped serving board | [YouTube](https://youtu.be/W9mtV9MnoDQ) |
| [CADja 1.2 demo (Atari ST, 1989)](cadja-atari/) | no, layout known | no | yes | a hayloft door hinge | [YouTube](https://youtu.be/B7GjMRcI9Ww) |
| [CAD project 1.3 demo (Atari ST, 1987)](cad-professional-atari/) | no, layout known | yes | yes | a ferry landing marker | [YouTube](https://youtu.be/dMOMII_FPAM) |
| [DynaCADD 2.04 demo (Amiga, 1992)](dynacadd-amiga-demo/) | no, layout known | no | yes | not yet | not yet |
| [Madori Windows 1.42 (Windows 3.1, 1997)](madori/) | no, layout known | yes | yes | a little one-floor house | [YouTube](https://youtu.be/tQVLnXcWNJg) |
| [TechSoft Perspectives demo (RISC OS, 1993)](perspectives-acorn/) | no, layout known | no | yes | not yet | not yet |
| [Perspektive 1.1 (Atari ST, about 1990)](perspektive-pd-atari/) | no, layout known | yes | yes | a barn that doesn't hide the henhouse | [YouTube](https://youtu.be/elNIC-aJpMI) |
| [RiscCAD Professional 8f demo (RISC OS, 2005)](risccad-demo/) | no, layout known | no | yes | a nine men's morris board | [YouTube](https://youtu.be/v9BYJH_LTU4) |
| [VariCAD 5.1 demo (Windows, 1997)](varicad-1997-demo/) | no, layout known | no | yes | not yet | not yet |
| [VariCAD 6.0 demo (Windows, 1998)](varicad-1998-demo/) | no, layout known | no | yes | not yet | not yet |
| [VariCAD 7.0 demo (Windows, 1999)](varicad-1999-demo/) | no, layout known | no | yes | a clothesline pulley | [YouTube](https://youtu.be/wwSkHIsJkWs) |
| [Vector 1.55 demo (RISC OS, 1999)](vector-riscos/) | no, layout known | no | yes | a sunflower drum head | [YouTube](https://youtu.be/sii3M3Az_us) |
| [WATT Mechanism Design Tool 0.71 demo (Windows, 2000)](watt/) | no, layout known | no | yes | a linkage to lift a hay rake tooth | [YouTube](https://youtu.be/e2cES4LPnOQ) |
| [MacDraft 1.2b (Macintosh, 1987)](macdraft-1/) | no, layout known | yes | yes | a parade covered wagon | [YouTube](https://youtu.be/qDjBoF5uTb4) |
| [Design Your Own Home: Architecture 2.5 (Apple IIGS, 1989)](design-your-own-home-architecture/) | no, layout known | yes | yes | a room for a hired man | [YouTube](https://youtu.be/ecroBs09xxA) |
| [AutoSketch 2.0 (Acorn Archimedes, 1989)](autosketch-acorn/) | no, layout known | yes | yes | a compass rose | [YouTube](https://youtu.be/cehmiEGtJN4) |
| [hamaPatch 2.9 (Windows, 2002)](hamapatch/) | no, layout known | yes | yes | a gold mortar and pestle sign | [YouTube](https://youtu.be/pF1C4cDZIC4) |
| [CADPAK-64 version 5 (Commodore 64, 1985)](cadpak-64/) | no, layout known | yes | yes | new braces for a wheel hoe | [YouTube](https://youtu.be/7S2CddnMAF0) |
| [Home Designer 2.4 (Commodore 128, 1987)](home-designer-c128/) | no, layout known | yes | yes | a privy with a crescent moon | [YouTube](https://youtu.be/EcF6-kMwRMk) |
| [VersaCAD 2.1 (Macintosh, 1989)](versacad-mac/) | no, layout known | yes | yes | a snowshoe | [YouTube](https://youtu.be/Z5MmOj0DG8U) |
| [Hi Res Architectural Design (Apple II, 1982)](hi-res-architectural-design/) | no, layout known | yes | yes | a pool table in a back room | [YouTube](https://youtu.be/rzDG3121qFg) |
| [Metasequoia LE 2.1a (Windows, 2003)](metasequoia-le/) | no, layout known | yes | yes | a wooden owl | [YouTube](https://youtu.be/C7rdgRtJnX8) |
| [FLASH! CAD (DOS, 1994)](flash-cad/) | no, layout known | yes | yes | a birthday cake | [YouTube](https://youtu.be/saxHftWGixc) |
| [Animasia 3-D (Apple IIGS, 1998)](animasia-3d/) | no, layout known | yes | yes | a clock pendulum | [YouTube](https://youtu.be/rI1tgrIv0cg) |
| [RiscCAD (Acorn RISC OS, 2001)](risccad-8/) | no, layout known | yes | yes | a toy passenger coach | [YouTube](https://youtu.be/Zh_w8mYHGLU) |
| [MiniCAD+ 1.0 (Macintosh, 1988)](minicad-mac-1/) | no, layout known | yes | yes | a mill water wheel | [YouTube](https://youtu.be/AaHJCDPu76Q) |
| [L'Architecte, ARCOS (Atari ST, 1987, in French)](architecte-atari/) | no, layout known | yes | yes | a voting booth | [YouTube](https://youtu.be/Ec6TPkCTHRY) |
| [Micro CADAM Cornerstone 1.3C (DOS, 1993)](micro-cadam/) | no, layout known | yes | yes | a gingerbread man | [YouTube](https://youtu.be/IFcA35Kws2k) |

## What is in a folder

- `how-to.md`: starting the program, finding your way round, every command that was tried, and the traps
- `features.md`: what it can do, how well each part works, and how well it films
- `size.md`: how big the program is, and how long a film should be
- `film-script.txt`: the narration of the film
- `pictures/`: the program's own screens
- `tools/`: the scripts that worked the mouse and keyboard in the emulator. They are copies for reference. `EMU_HOST` stands for the machine the emulator ran on

## Rules

- Write down only what was seen on the real program. Mark anything that was only read, in a manual or a help text.
- Say which version it was, where it came from, on what terms, and how it was started.
- No programs, ROMs, fonts, manuals or saved emulator memory in here. Say where they can be found.
- No names of people, and nothing private.
- Commit after each session with a program, so that nothing is lost.
