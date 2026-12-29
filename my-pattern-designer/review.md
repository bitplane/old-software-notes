# My Pattern Designer 1.05 (demo): review notes for `../guide.md`

Written 2026-12-29 by the Write stage. Detail for every command is in `explored.md` (tried / from help / open),
`options.md`, `catalog.md`; how to run it in `how-to.md`.

## Left alone on purpose (for the owner)
- **The demo cannot save or load patterns** (Load, Import and Save Pattern are greyed), and prints only the four fit
  test garments. **No workaround (keys, activation codes, patching, file swapping) was attempted**, and the guide
  describes none. So there is no `.pat` test data: only measurement sets and PostScript prints.
- The exploration notes noticed that the fit test buttons load `.pat` files by file name. Swapping another file in under
  such a name was not tried.
- Copying `mypatterns`, `myfabrics` and `MPDAlias.txt` to the Desktop (in the guide) only lets the program find its own
  files when Internet Explorer's current folder is the Desktop. It unlocks nothing the demo does not offer.
- Import Measurements without Dress Shop also leaves **Complete Chart** (a Pro entry, otherwise shown by Preview
  MPD-Pro) in the Size menu (`compChart=1`). The guide warns off Import but does not mention this, so as not to point to
  a way into a Pro screen. What that screen allows in the demo was not tried.
- To do more (save/load `.pat`, print catalog garments) a full or activated copy is needed.

## How it was run
- QEMU (TCG, no KVM), Windows 98 SE + IE 6 SP1, no network, guest clock 15 January 2007, PostScript printer on FILE:.
- Explore stages: program unpacked from the update under wine, copied in, registered with `tools/MPD.REG`, started with
  `iexplore -k` (kiosk) from a batch file.
- Write stage: on a copy of the disk, the hand install, its registry keys and Desktop files were removed, then
  **`MPD_1_05_update.exe` was run inside Windows 98**. It installed, and `Catalog.htm` started by double-click or
  `iexplore` in an ordinary window. Checks below marked (W) were made on that install.
- Not a clean Windows: the machine had had the program before (hand copy, not an InstallShield install). Its folder,
  Desktop files and the 38 keys in `MPD.REG` were removed first. Control: after removing the keys again, `Catalog.htm`
  opens blank with a script warning, so the removal works and the installer did register the components.

## Checked or re-checked on screen (W)
Installer and first run; Desktop as current folder under a normal launch; fit test buttons dead until `MyPatterns` is
copied; printer icon opens Ready To Print despite its red X; Quit does nothing; fresh-install toolbar (grid,
measurements, reference off, right side); wizard save and Save As folder; description search (`dress`, `dresses`,
`waisted dress`, `pants`, `coat`, `jumper`, `shirtwaist`, `hoodie`, `culottes`); Options Summary hood name; Darts and
Closure Defaults; Import Measurements doubling; loading the doubled file; all seven `.mea` files reopened.

## Corrected from the earlier notes
- "Measurement lines on, left side" were remembered settings, not defaults.
- Darts Defaults hides the front half on the opening shirt only; on catalog blouse 112123 it changed nothing.
- "Rounded Hood" for a Crown Dart Hood is not a one-off: the summary's list is No/Pointed/Rounded Hood, so Pixie shows
  as Pointed (seen) and Crown Dart as Rounded (seen before). What Rounded Hood shows is untried.
- Five of the six old reopen pictures showed Hips "Front 3%", which is not in the files: a scripted click hit the radio
  button. All reopen pictures were retaken (dialog only) and one added for the doubled file.

## Only from the manual, the maker's pages or the program's source
Marked in the guide with *(manual)*, *(maker's pages)*, *(program files)*. In short: how to measure, common mistakes,
sewing and adjusting the fit garments, joining pages and banner printing, activation, Load Pattern, dragging in the
layout tool, Halter/Wrap/Asymmetric/Cowl/Tank neck dialogs, knit, pleated, princess, tiered, gored and circle settings,
most pocket/hood/belt entries, coat/vest lengths, Pro-only items, the change notes.

Unmarked but read from source rather than seen (a reviewer may want marks or a check):
- Length list for skirts was seen; "and dresses, jumpers" is from source. Men's lists were walked once.
- Alias words other than jeans, shirtwaist, hoodie, culottes: the guide gives the whole list as *(program files)*.
- Neck fields list (which boxes show for which neck) is partly from source.
- `.pat` description: from source and the 95 shipped files; none was ever loaded or saved.

## Not tried
Fabric Layout: Lock, Clear all, dragging, Zoom, other widths, Nap, Bias, other grids. Print Summary. Page Setup
changes and margins. Centimetres in Options dialogs. Typed values in most Options boxes. Long file names and large-dpi
settings (no difference seen). Activation screens (viewed, nothing entered). View Intro Demo with `help\Demo.exe`.
The web links (no network). Girl's Pants/Waisted/Jumpers/Outerwear, Boy's Pants/Outerwear, Vest and Tunic past the style
list. Men's fit test drafts. Search "with #". Real paper printing: page joins were never checked physically. IE 5.0 was
only seen clipping menus. No other Windows version.

## Seen only once: retry these
- Resource exhaustion after about 20 prints (and once after 1 h 45 min): may be the emulator as much as Windows 98.
- Value over 100 "still used"; comma message.
- Men's wizard example 39 / 34; Fabric Layout figures 46.33 in / 1.287 yd.
- Sleeve, Princess Line and Yoke Defaults (opening shirt only); Pattern Settings Defaults (blouse sloper only).
- Name characters (`&` shown as underline).
- Girl's "released soon" note and the Girl's lists.
- `skirt` / `flared skirt` description search (earlier stage only).

## For a reviewer
1. Install from the update on a really clean Windows 98 + IE 6 and confirm first run.
2. Retry the Defaults table on a catalog garment of each kind.
3. Print a fit test at 100% to PostScript and measure a known line.
4. Look at whether a launcher or `.hta` of the maker's survives anywhere (it would fix the current folder and Quit).
