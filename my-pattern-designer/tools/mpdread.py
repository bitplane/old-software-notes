#!/usr/bin/env python3
"""mpdread.py FILE... : read My Pattern Designer 1.05 files. Run with python3 -I.

.mea  measurement set (also MPDMeasurements.mea, the current set)
.pat  saved pattern: design choices, not geometry
.txt  MPDSettings.txt (key=value)
.ps   a pattern printed through the Windows 98 PostScript driver: lines and lettering

Options: --all (every .mea/.pat field, zeros too)   --lines (every printed segment)
See ../format.md.
"""
import re
import sys

# .mea fields 0..63, from the program's "UserMeas Table" comment (CatSizeChart.htm)
MEA = ("name back_armhole_depth ribbing neck shoulder_length shoulder_slope_front shoulder_slope_back "
       "across_shoulder_front across_shoulder_back across_chest across_back full_length_front full_length_back "
       "center_length_front center_length_back bust_front bust_back bust_depth high_bust bust_radius "
       "under_bust_front bust_span side_length waist_front waist_back front_armhole_depth arm_length bicep "
       "body_type dress_waist_offset elbow wrist around_hand ab_depth elbow_depth abdomen_front abdomen_back "
       "hip_front hip_back front_crotch_length back_crotch_length inseam floor_waist_side floor_waist_front "
       "floor_waist_back floor_hip floor_knee floor_ankle floor_hem upper_thigh mid_thigh knee dress_dart_offset "
       "calf ankle ankle_heel height body_depth floor_waist_front_straight floor_waist_back_straight "
       "high_waist_front high_waist_back high_waist_offset date").split()
# fields 64.., from updateMeasurements() in Catalog.htm
MEA += ("front_crotch_ext back_crotch_ext y_offset_front y_offset_back top_size_index bottom_size_index "
        "size_standard size_chart height_entered bust_entered waist_entered abdomen_entered hip_entered "
        "shoulder_width_entered shoulder_drop_entered shoulder_length_entered across_back_entered "
        "bust_depth_entered bra_band_entered bra_cup_entered arm_length_entered bicep_entered "
        "armhole_depth_entered waist_side_entered waist_front_entered waist_back_entered "
        "center_length_front_entered thigh_entered inseam_entered crotch_front_entered crotch_back_entered "
        "side_seam_entered crotch_mods crotch_front_ext_entered crotch_back_ext_entered "
        "back_armhole_depth_entered crotch_front_cy1 crotch_front_cx2 crotch_front_cy2 crotch_back_tipx "
        "crotch_back_tipy crotch_back_cx1 crotch_back_cy1 crotch_back_cx2 crotch_back_cy2 bust_split "
        "waist_split hip_split chart_mod_height chart_mod_girth").split()

# .pat fields by index, from the pRec[] assignments in CatMain.htm
PAT = {}
for chunk in ("0 pattern_class Seam JacketLength CasingSize CuffWidth CuffHeight KickPleatWidth KickPleatHeight "
              "vknitFlag fDartAdjust bDartAdjust FrontDart BackDart knitFlag FacingWidth PantsHem SkirtHem "
              "BlouseHem CenterSeam yokeGatherTop yokeGatherBot shoulderExt ShoulderDartWidth frenchAngle "
              "frenchOffset SkirtFlare ButtonOverlap FlyWidth FlyHeight SPHeight SPWidth CPHeight CPWidth "
              "COHeight COWidth PPHeight PPWidth POHeight POWidth WaistbandWidth yOffsetFront yOffsetBack "
              "neckLeft neckRight BackNeckDepth FrontNeckDepth neckWidthOffset strapWidth CollarHeight "
              "CollarEdge CollarStand flarePivot SleeveCuff WaistLevel skirtOffsetRight skirtOffsetLeft",
              "61 bottomIndex topIndex GarmentType BGarmentType TGarmentType Garment DressHem SleeveHem "
              "PleatSize InseamCreep AbEase frontWaistEase HipEase frontBustEase capEase BicepEase ArmholeEase "
              "CrotchEase ShorterInseam KneeEase ThighEase AnkleEase braStrapWidth braStrapLength "
              "braStrapOffset braCupAngle braCupWidth braSideAngle braBottomWidth",
              "134 ShirtPocket", "136 TwoPieceDress wBand",
              "295 suppressLining patternID PHSH UID PTP artDirectory topGarment botNum topFabric bottomFabric "
              "topColor bottomColor bottomGarment headNum bottomLess TwoPieceDress2 dartFlag armGarment headPic "
              "beltPic pocketPic flapPic topFlapPic collarPic hemPointX hemPointY liningFlag closurePic "
              "KickPleatPos dartPic flyPic",
              "377 waistLevelOffset BeltWidth", "380 VentHeight BeltLength coatEase princessFlag sPads "
              "frontYokeType backYokeType yokePointX yokePointY backWaistEase backBustEase frontY backY"):
    words = chunk.split()
    for offset, word in enumerate(words[1:]):
        PAT[int(words[0]) + offset] = word


def keyvalues(path):
    out = {}
    with open(path, encoding="latin-1") as handle:
        for line in handle:
            key, sep, value = line.rstrip("\r\n").partition("=")
            if sep:
                out[key] = value
    return out


def read_mea(path):
    """-> [ {field name: string} ], usually one. Values are inches whatever the display setting.
    Import Measurements run without Dress Shop rewrites the set with the record twice."""
    fields = keyvalues(path)["Records"].split(":")
    while fields and fields[-1] == "":      # the record ends with a run of colons
        fields.pop()
    starts = [0] + [i for i in range(100, len(fields) - 63)
                    if fields[i] == fields[0] and fields[i + 63] == fields[63]]
    return [{MEA[i] if i < len(MEA) else "field%d" % i: v for i, v in enumerate(fields[a:b])}
            for a, b in zip(starts, starts[1:] + [len(fields)])]


def read_pat(path):
    fields = keyvalues(path)["Pattern"].split(":")
    return {PAT.get(i, "field%d" % i): v for i, v in enumerate(fields) if v != "" or i in PAT}


TEXT = re.compile(r"(-?\d+) (-?\d+) M\s+-?[\d.]+ -?[\d.]+ \(((?:\\.|[^\\)])*)\)A")
LINE = re.compile(r"(-?\d+) (-?\d+) N M ((?:-?\d+ -?\d+ (?:- )?)+)([^K\n]*?)\bK\b")
STATE = re.compile(r"([\d.]+) Lw|([\d.]+) ([\d.]+) ([\d.]+) sco")
MATRIX = re.compile(r"/mysetup \[ ([-\d.]+) 0 0 ([-\d.]+) ([-\d.]+) ([-\d.]+) \]")


def signed(value):
    """The driver keeps 16-bit coordinates: the grid's 36000-unit lines come out as -29536."""
    number = int(value)
    return number + 65536 if number < -20000 else number


def unescape(text):
    return re.sub(r"\\([0-7]{1,3}|.)",
                  lambda m: chr(int(m.group(1), 8)) if m.group(1)[0] in "01234567" else m.group(1), text)


def read_ps(path):
    """-> (units per point, [page]); a page has 'lines' (x0, y0, x1, y1, width, (r, g, b)) and
    'texts' (x, y, string, (r, g, b)), in printer device units (600 dpi), origin top left, y down."""
    with open(path, encoding="latin-1") as handle:
        data = handle.read().replace("\r", "")
    matrix = MATRIX.search(data)
    scale = float(matrix.group(1)) if matrix else 0.12
    pages = []
    for chunk in re.split(r"^%%Page: \d+ \d+$", data, flags=re.M)[1:]:
        chunk = re.sub(r"%%Begin(Resource|Font|ProcSet).*?%%End\1", "", chunk, flags=re.S)
        texts = []
        for found in TEXT.finditer(chunk):
            colours = [st for st in STATE.finditer(chunk, 0, found.start()) if st.group(2)]
            colour = tuple(float(v) for v in colours[-1].groups()[1:]) if colours else (0.0, 0.0, 0.0)
            texts.append((signed(found.group(1)), signed(found.group(2)), unescape(found.group(3)), colour))
        lines, width, colour, done = [], 1.0, (0.0, 0.0, 0.0), 0
        for found in LINE.finditer(chunk):
            for st in STATE.finditer(chunk, done, found.end()):
                if st.group(1):
                    width = float(st.group(1))
                else:
                    colour = tuple(float(v) for v in st.groups()[1:])
            done = found.end()
            x, y = signed(found.group(1)), signed(found.group(2))
            steps = [signed(v) for v in found.group(3).split() if v != "-"]
            for dx, dy in zip(steps[::2], steps[1::2]):
                lines.append((x, y, x + dx, y + dy, width, colour))
                x, y = x + dx, y + dy
        pages.append({"lines": lines, "texts": texts})
    return 1 / scale, pages


def main(argv):
    every, dump = "--all" in argv, "--lines" in argv
    for path in (a for a in argv if not a.startswith("--")):
        print("==", path)
        low = path.lower()
        if low.endswith(".mea") or low.endswith(".pat"):
            records = read_mea(path) if low.endswith(".mea") else [read_pat(path)]
            for number, record in enumerate(records, 1):
                if len(records) > 1:
                    print("  -- record %d of %d" % (number, len(records)))
                for key, value in record.items():
                    if every or value not in ("0", "", "-1", "undefined"):
                        print("  %-28s %s" % (key, value))
        elif low.endswith(".ps"):
            per_point, pages = read_ps(path)
            for number, page in enumerate(pages, 1):
                xs = [v for seg in page["lines"] for v in (seg[0], seg[2])]
                ys = [v for seg in page["lines"] for v in (seg[1], seg[3])]
                box = "x %d..%d y %d..%d" % (min(xs), max(xs), min(ys), max(ys)) if xs else "no lines"
                colours = {}
                for seg in page["lines"]:
                    colours[seg[5]] = colours.get(seg[5], 0) + 1
                print("  page %d: %d segments, %s (%g units per point)" % (number, len(page["lines"]), box, per_point))
                print("    colours:", ", ".join("%g/%g/%g x%d" % (c + (n,)) for c, n in sorted(colours.items())))
                for x, y, text, _ in page["texts"]:
                    print("    text %5d %5d %s" % (x, y, text))
                if dump:
                    for seg in page["lines"]:
                        print("    line %d %d %d %d w%g %g/%g/%g" % (seg[:5] + seg[5]))
        else:
            for key, value in keyvalues(path).items():
                print("  %-20s %s" % (key, value))


if __name__ == "__main__":
    main(sys.argv[1:])
