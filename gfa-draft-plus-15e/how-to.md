# Running GFA-DRAFT plus 1.5E here

Copy `tools/*` (start.sh, quit.sh, drive.py, d.sh, x.sh; read_gfa15.py stays in notes) to `WORK/scripts`, `WORK=~/work/gfa-draft-plus-15e`.

```sh
tools/box timeout 100 bash ~/work/gfa-draft-plus-15e/scripts/start.sh   # Xvfb :123 + Hatari 2.6.1, EmuTOS 1.3, ST, mono
tools/box bash WORK/scripts/quit.sh                                                       # stops only those two
```
Inside the box `~/work/JOB` is the work folder. Drive C is `WORK/st`. The first file selector comes after about 25 s.

A step script does `. WORK/scripts/x.sh` and then uses: `menu X Y`, `opt Y` (Options), `win Y` (Window), `com`, `cmd "MA 20,20;DA 80,40"`, `saveas NAME.000`, `name NAME.000` (open selector), `newimg`, `edit`, `c X Y`, `m X Y`, `s name` (screenshot). Screen x = 5 + 4·mm, y = 380 − 4·mm in the start view. Menu titles x: Desk 40, Preset 96, Lines 155, Window 215, Symbols 283, Options 355, Image 427, File 487; items are 16 px apart from y=28.

A faster driver, used for `testdata/fine` (1 January 2027), is in `tools/fine/` (`WORK=~/work/gfa-draft-plus-15e`, display :468): `g.py` (pointer, menus, dialogs), `make.py NAME...` with `recipes.py`, `reopen.py NAME...`. File > Read image works over and over in one session, and a name that doesn't exist gives a blank sheet. Type `-` with the keypad minus (`KP_Subtract`): the main key arrives as `/`.

Driving traps: the first key that opens the command box eats the next one unless you pause (x.sh `cmd` does). A second file selector opened in one session often loses all typed keys; restarting and using the start selector is reliable. Window selection needs a drag from upper left to lower right.
