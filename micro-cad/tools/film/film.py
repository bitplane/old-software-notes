#!/usr/bin/env python3
"""The film's lines: narration, what the mouse does, and where the camera looks.
  film.py voice            make the narration WAVs
  film.py rehearse|record  drive the program on :298, timed to the lines; writes cues.json
Actions are drive.py actions; "cam:NAME" moves the camera; units are inches (4 pixels) from the 3-D view's centre."""
import json, os, subprocess, sys, time, wave
B = __import__("os").path.expanduser("~/work/micro-cad")
W = __import__("os").environ.get("W", ".")
sys.path.insert(0, B + "/scripts")
def P(X, Y): return f"{424+4*X},{226-4*Y}"
def G(x1, y1, x2, y2, b=1): return f"g:{P(x1,y1)},{P(x2,y2)},{b}"
def M(X, Y): return "m:" + P(X, Y)
PARK = M(46, -46)

LINES = [
("why", "Stove wood's been sittin' on my porch boards all fall, soakin' up wet from underneath. I aim to build it a rack, right under the kitchen window.",
  ["cam:full", "w:5.5"]),
("name", "This is Micro Cad, two point oh, for DOS, from nineteen ninety-two. The whole program is twenty-nine thousand bytes.",
  ["m:360,300", "c", "w:3.0", "c", "w:0.8"]),
("tour", "No menus. Thirty-two little pictures down the side, and two mouse buttons. Rest on one, and it says up top what each button does.",
  ["cam:icons", "m:12,12", "w:0.8", "m:44,42", "w:0.8", "m:12,72", "w:0.9", "m:12,192", "w:1.0", "m:44,372", "w:0.8"]),
("zoom", "First I zoom in, twice. That's four times normal.",
  ["cam:full", "i:zoom", "i:zoom"]),
("windows", "Then I ask for the windows. Front, side and top, and a big one that shows it in three D.",
  ["i:windows", "w:0.8", "m:136,80", "w:0.4", "m:136,220", "w:0.4", "m:136,370", "w:0.4", "m:424,226"]),
("dims", "Right click that same picture three times, and it'll write the sizes on what I draw, in feet and inches. One step is one inch.",
  ["i:windows,r", "w:0.5", "i:windows,r", "w:0.5", "i:windows,r", "w:0.6"]),
("overlay", "And this one has the colors cover each other, 'stead of mixin'.",
  ["i:overlay", "w:0.5"]),
("floor", "Porch floor first, with the level line. I'll paint it red. I don't care how long it is, so one tap on erase takes the number off and leaves the line.",
  ["i:hv", G(-46,-28,44,-28), "w:0.6", "i:color2", "w:0.8", "i:erase"]),
("sill", "Now here's what settles everything. My window sill is four feet off that floor. Stack wood past that, and there goes my window.",
  ["i:hv", G(-40,-28,-40,20), "i:color0", "cam:tall", PARK]),
("window", "The window sets on top of that line. Drag a box corner to corner, and take its numbers off.",
  ["cam:full", "i:rect", G(-18,20,18,42), "i:erase"]),
("panes", "Then a bar up and a bar across, for the panes. It ain't for looks. It's so I can see the rack stays under it.",
  ["i:hv", G(0,20,0,42), "i:erase", G(-18,31,18,31), "i:erase", "cam:tall", PARK]),
("skid", "The rack rides up on two skids, so the wet can't get to it. Micro Cad makes a box as deep as it is wide. My wood's cut sixteen inches, so I drag this one sixteen wide.",
  ["cam:full", "i:cube", "cam:low", G(-32,-28,-16,-24), "w:2.5", "cam:full", "i:color1"]),
("squeeze", "Then I take hold with the right button and squeeze it to four. It stays sixteen deep. That's the whole trick to boxes here.",
  ["i:move", "cam:low", "w:0.3", G(-16,-24,-28,-24,3), "w:2.0", PARK]),
("skid2", "Skids don't need numbers. Then clone it, and drag the copy down to the other end.",
  ["cam:full", "i:erase", "i:clone", G(-20,-10,40,-10), "w:0.5"]),
("deck", "The bed is a two inch plank. Same trick. Draw it short, then pull it out to five foot four. The sizes run along down below while I drag.",
  ["i:cube", G(-32,-24,-16,-22), "i:move", G(-16,-22,32,-22,3), "cam:low", PARK]),
("end", "Next an end board, three feet tall. Draw it fat, then squeeze it down to two inches, same as the skid.",
  ["cam:full", "i:cube", G(-32,-22,-16,14), "w:0.3", "i:move", G(-16,14,-30,14,3), "w:0.5"]),
("end2", "Clone that one, too, and set it at the far end.",
  ["i:clone", G(-20,0,42,0), "w:0.5"]),
("check", "Now, does she clear the window? To the top of the end board, three foot six. From there up to the sill, six inches. That'll do.",
  ["i:hv", G(38,-28,38,14), "w:0.4", G(38,14,38,20), "cam:tall", PARK]),
("stick", "Time to fill it. A stick of split wood is a box, too. Draw it, squeeze it down to eight by eight, paint it orange, and take its numbers off.",
  ["cam:full", "i:cube", G(-29,-22,-13,-6), "i:move", G(-13,-6,-21,-14,3), "i:color3", "w:0.6", "i:erase"]),
("row", "Clone it and drag, clone it and drag. A clone don't bring along numbers you took off. Each copy makes the next one. Six across is a row.",
  ["i:clone", "cam:rack"] + [G(-20,4,-10,4)]*5 + ["w:0.3"]),
("group", "I don't care to copy sticks one at a time. So I pick find, then hold the right button on each stick in the row. They blink, and now they're one bunch.",
  ["cam:full", "i:find", "cam:rack"] + sum([[M(x,-18), "H:0.7"] for x in (-29,-19,-9,1,11,21)], []) + [PARK]),
("stack", "Clone the bunch, and set it on top. Again. And once more. I put each row a hair off, 'cause nobody stacks wood that neat.",
  ["cam:full", "i:clone", "cam:rack", "w:0.4", G(0,26,1,35), "w:0.8", G(1,35,0,44), "w:0.8", G(0,26,1,35), "w:0.6", PARK]),
("title", "It wants a name, or come spring I won't know what I was lookin' at. Pick the letters, click where it starts, and type. Then paint that green.",
  ["cam:full", "i:text", "cam:low", M(-13,-36), "c", "t:STOVE WOOD RACK", "k:Return", "w:0.4", "cam:full", "i:color1", PARK]),
("away", "Now I put the windows away, and have a look at her.",
  ["i:windows", "w:1.0"]),
("iso", "Right click the crossed lines for other ways of lookin'. First this one, at a slant. Click again, and it's what they call isometric.",
  ["i:axis,r", "w:3.0", "i:axis,r", "w:1.0"]),
("look", "There's my rack. Two skids, a bed, two ends, and twenty-four sticks. Every box of it is drawn in three D, just from those few drags.",
  ["m:600,440", "w:8"]),
("persp", "Once more takes me back to plain perspective.",
  ["i:axis,r", "w:1.0"]),
("spin", "Hold the right button on the spin picture, and the view swings round for as long as you hold on.",
  ["spin:1.4", PARK, "w:1.0"]),
("normal", "Right click the square one to set it straight. That puts the zoom back too, so in I go again.",
  ["i:normal,r", "w:0.8", "i:zoom", "i:zoom", "w:0.8"]),
("save", "There ain't a save button. Right click the erase picture for a clean screen, and it writes the drawin' to disk on the way out.",
  ["i:erase,r", "w:2.5"]),
("back", "This little stack of pages fetches it back, with the date, the time, and its number.",
  ["i:portfolio", "w:1.5", "cam:stamp", "m:560,40", "w:2.0"]),
("done", "Five foot four of rack, three foot six high, and six inches shy of the sill. I'll cut boards Saturday, if it don't rain on the pile first.",
  ["cam:end", PARK, "w:7"]),
]

def dur(k):
    with wave.open(f"{B}/voice/{k}.wav") as w: return w.getnframes() / w.getframerate()

def voice():
    for k, text, _ in LINES:
        if not os.path.exists(f"{B}/voice/{k}.wav"):
            subprocess.run(["timeout", "300", "nice", "-n", "10", W + "/shared/voice/speak", f"{B}/voice/{k}.wav", text], check=True)
        print(k, round(dur(k), 2), flush=True)

def run(shots):
    import drive
    cues, log, t0 = [], [], time.time()
    now = lambda: round(time.time() - t0, 3)
    for k, text, acts in LINES:
        start = now(); c = {"id": k, "start": start, "cams": []}
        for a in acts:
            log.append([now(), k, a])
            if a.startswith("cam:"): c["cams"].append([now(), a[4:]])
            elif a.startswith("spin:"):
                drive.glide(*drive.IC["spin"]); time.sleep(0.4); drive.press(3, float(a[5:]))
            else: drive.act(a)
        c["acted"] = now()
        left = start + dur(k) + 0.6 - now()
        if left > 0: time.sleep(left)
        c["end"] = now(); cues.append(c)
        if shots: drive.act("s:r_" + k)
        print(k, "acts %.1f voice %.1f" % (c["acted"] - start, dur(k)), flush=True)
    log.append([now(), "exit", "i:dos"])
    if not shots: drive.act("i:dos"); time.sleep(2.0); drive.act("c"); time.sleep(3.0)
    json.dump({"t0": t0, "cues": cues, "log": log, "presses": [[round(p - t0, 3), b] for p, b in drive.PRESSES]}, open(f"{B}/cues.json", "w"), indent=1)

if __name__ == "__main__":
    if sys.argv[1] == "voice": voice()
    else: run(sys.argv[1] == "rehearse")
