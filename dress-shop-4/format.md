# Dress Shop 4 Lite: what it saves

The program has one thing to save: **sets of body measurements**, written by the Save button on
the Enter Measurements page as Internet Explorer cookies. It writes no pattern or project
file. Garment, option and fabric choices are not written (see `explored.md`).

Reader: `tools/ds4cookie.py FILE` (`-a` for hidden slots, `-j` for JSON). Test files and their
pictures: `../testdata/`.

"Seen" below means it was in a file the program wrote; "source" means read from the page's
JavaScript (`MeasureQuick.htm`, `TitleMeasure.htm`) and not made to happen.

## The file

`C:\WINDOWS\Cookies\USER@C__DS4_[N].txt` on Windows 98 (seen). `USER` is the Windows user
name (`anyuser` with no logon), `C__DS4_` comes from the program's folder `C:\DS4`, and `N`
changes from save to save (seen 1 and 2). On other Windows versions the folder differs.

It is Internet Explorer's own cookie file: text, lines end in LF, and each cookie is nine lines:

| Line | Content |
|---|---|
| 1 | name |
| 2 | value |
| 3 | where it belongs: `~~local~~/C:\DS4\` |
| 4 | flags, `0` |
| 5, 6 | expiry time, a Windows FILETIME as two decimal numbers, low 32 bits then high |
| 7, 8 | time written, the same way |
| 9 | `*` |

Cookies (seen):

| Name | Value | Lasts |
|---|---|---|
| `Records` | all the measurement sets | **1 year** after the last Save (source: `expireDate.getDate()+365`; seen in the file: written 2002-03-01, expires 2003-03-01) |
| `currentRecord` | number of the set last shown, from 1 | about 10 years |
| `PageWidth`, `PageHeight` | printed page, inches: `7.5`, `9.5` | about 5 years |
| `PageScale`, `BW`, `LeftRight` | print settings, `0` | about 5 years |

The source can also write `username`, `measureSet` and `cdw` (activation); none was written.

The folder is part of the cookie's address: a copy of the program in another folder does not
see these sets (from how IE cookies work; not tried).

## The `Records` value

```
,SET,SET,...
```

It always starts with a comma (the list's element 0 is empty). Sets are numbered from 1 in the
order they were added. Each set is 59 fields, each followed by `:` (so there is one colon at
the end):

```
inches:Test A:0:0:0:5.25:17.75:17 1/8:14.5:15:0:0:17.5: ... :11.5:0:March 1 of 2002:
```

| Field | Content |
|---|---|
| 0 | `inches` or `cm.` (with the full stop) |
| 1 | name, as typed |
| 2 | set type. `0` in every set Lite wrote. Source: other products use 1 to 3 for other forms, and a value over 30 here makes the program treat a set as metric (see below) |
| 3 to 57 | 55 measurements, in the fixed order below |
| 58 | "Last modified on", text: `March 1 of 2002` (month name, day without a leading zero, "of", year), from the computer's clock at Save |

`,` `:` `;` and `=` are the separators of this format, and the program does not protect them
in names (see "Names" below).

### Slots

**Bold** = a box on Lite's Quick Fit page. The others are boxes of the fuller 58-measurement
forms; Lite writes `0` in them, or a standard size's value if the set was filled from the
"choose standards" list.

| | | | |
|---|---|---|---|
| 3 Ribbing | 17 **Bust Back** | 31 Elbow Bent | 45 **Floor to Waist Back** |
| 4 Neck Circumference | 18 **Bust Depth** | 32 **Wrist** | 46 **Floor to Hip** |
| 5 **Shoulder Length** | 19 **High Bust** | 33 Around Hand | 47 Floor to Knee |
| 6 **Shoulder Slope Front** | 20 Bust Radius | 34 Abdomen Depth | 48 Floor to Ankle |
| 7 **Shoulder Slope Back** | 21 Under Bust Front | 35 Elbow Depth | 49 Floor to Hem |
| 8 **Across Shoulder Front** | 22 **Bust Span** | 36 **Abdomen Total** | 50 Upper Thigh |
| 9 **Across Shoulder Back** | 23 **Side Length** | 37 (abdomen back) | 51 Mid Thigh |
| 10 Across Chest | 24 **Waist Total** | 38 **Hip Total** | 52 Knee Straight |
| 11 Across Back | 25 (waist back) | 39 (hip back) | 53 Knee Bent |
| 12 **Full Length Front** | 26 Armhole Depth | 40 **Crotch Length** | 54 Calf |
| 13 **Full Length Back** | 27 **Overarm Length** | 41 (crotch back) | 55 Ankle |
| 14 Center Length Front | 28 **Bicep** | 42 **Inseam** | 56 **Ankle/Heel** |
| 15 Center Length Back | 29 Forearm Circumference | 43 **Floor to Waist Side** | 57 Height |
| 16 **Bust Front** | 30 Elbow Straight | 44 **Floor to Waist Front** | |

**The four "Total" boxes** sit in the "front" slots 24, 36, 38 and 40 of the fuller forms, and
the "back" slots 25, 37, 39 and 41 are left over. Typing in a Total box sets its back slot to
`0` (source; seen for crotch). Filling from a standard size puts front + back in the front
slot and leaves the standard's back value in the back slot: Size 10 gives Waist Total `29`
with `13.75` behind it. Only the front slot is used for drafting (source).

The program makes up the slots Lite does not show when it drafts, from the shown ones (source,
`Saveit()`): for example Waist front = 0.51 and back = 0.49 of Waist Total, Hip 0.48 / 0.52,
Crotch 0.4 / 0.6, Upper Thigh 0.55 of Hip Total.

### Values

- Stored **as typed**, as text: `17.25`, `16 7/8`, `3 1/8`, `9 1/2`. A fraction is a space
  then `n/d`; a bare `7/8` is allowed. Decimals and fractions can be mixed in one set.
- Save writes `0` for an empty box (seen).
- A trailing `"` is removed when the drafting reads the value, not from what is stored (source).
- `NaN` appears in boxes after picking a standard size while in Metric (seen on screen), and
  would be stored if saved (source).
- **Metric** converts every slot (not the date) as `round1(value x 2.54)`, to one decimal, and
  turns fractions into decimals: `16 7/8` becomes `42.9`. Converting back gives one-decimal
  inches, not the old text.

## The units bug

A set saved in Metric is written with `cm.` in field 0 and centimetre numbers, but Lite never
reads field 0. It decides from field 2 ("value over 30 means metric"), which Lite leaves at
`0`. So **the next time the set is loaded, the box says "inches", the button says "Metric",
and the centimetre numbers are taken as inches**. Seen after moving between sets, and after a
full restart of Windows; a skirt drafted from such a set was 2.54 times too big (65" x 28" of
fabric reported).

A reader should trust field 0: it is what the numbers were when they were saved. A set that
was loaded wrong and saved again will say `inches` and hold centimetre values; very large
numbers (waist over 60) give it away.

## Names

The Name box replaces commas with dashes (seen), except a comma in the first place (source).
The other separators are not protected:

- `:` splits the name: `Ann: 8` loads as `Ann`, and every later field is read one place on (seen).
- `;` ends the cookie's value there: `Ann; B` saved on the first set of 11 left only
  `,inches:Ann` in the file, and all the other sets were lost (seen).
- `=` should cut the value the same way when it is read (source, `cookieVal`).

## Losing and moving sets

- After the `Records` cookie expires (a year from the last Save) the form comes up blank, with
  no message (seen, clock moved forward; the settings cookies had not expired).
- A saved `Records` file copied over Internet Explorer's cookie file was **not** read: the
  program started with no sets and IE removed the file (two tries, Windows 98, IE 5.0). IE's
  File > Import and Export was not tried.
- On first entering the page with no cookies at all, the program saves a blank set by itself
  (the NOTE message).
