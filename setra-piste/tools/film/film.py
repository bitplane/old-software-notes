#!/usr/bin/env python3
"""The film, part by part: python3 film.py WORK PART   (PART: p1..p7, ends)"""
exec(open(__file__.rsplit("/", 1)[0] + "/lib.py").read())
CMD = (437, 722)


def p1():   # the ground
    cue("b01"); zoom(); at(1.6); newfile(2)
    click(785, 446, after=0.5)
    cue("b02"); at(2.2); menubar(23, 31, (29, 111))
    typed("C:\\routes\\hill.xyz", 0.3); key("Return", 0.6)
    zoom(512, 400, 700); click(613, 458, after=1.0); click(655, 491, after=0.8); click(596, 498, after=0.5)
    cue("b03"); zoom(); point((230, 200), (420, 500), (560, 160))
    cue("b04"); at(0.5); menubar(340, 31, (366, 53)); zoom(512, 420, 700); click(514, 425, after=0.5, wait=2)
    click(516, 414, after=0.3); zoom()
    cue("b05"); menubar(340, 31, (386, 87)); zoom(512, 390, 640); typed("0.5", 0.6); key("Return", 1.0); key("Return", 0.6); zoom()
    cue("b06"); at(0.4); click(433, 55, after=0.4); zoom(512, 390, 640); click(438, 369, after=0.6); click(551, 431, after=0.4); zoom(460, 370, 900)
    point((372, 470), (380, 340), (500, 180), (540, 250))


def p2():   # the plan
    cue("c01"); zoom(); at(1.0); newfile(0)
    cue("c02"); at(0.4); menubar(23, 31, (40, 118), (200, 118)); typed("C:\\routes\\hill.seg", 0.3); key("Return", 1.0)
    click(286, 55, after=0.6)
    cue("c03"); at(0.6); click(*CMD, after=0.2); zoom(400, 560, 800)
    command("POI P1 0 0", "POI P2 210 0", "POI P3 430 110"); zoom()
    cue("c04"); zoom(400, 560, 800); command("DRO D1 P1 P2", "DRO D2 P2 P3"); zoom(); point((420, 420))
    cue("c05"); zoom(400, 560, 800); at(0.6); command("DIS R1 250"); command("DIS L1 50")
    cue("c06"); zoom(400, 560, 800); command("LIA C1 D1 D2 LONG L1 R1 LONG L1", gap=1.0); zoom(470, 370, 700); point((400, 380), (520, 340))
    cue("c07"); zoom(400, 560, 800); command("AXE A1 P1 D1 C1 D2 P3 FIN", gap=1.0); zoom(470, 370, 900); point((240, 400), (520, 360), (700, 260))
    cue("c08"); zoom(400, 560, 800); command("ZON A1 0 15", gap=0.5); command("TAB A1 PIS", gap=0.7)
    zoom()
    for i in range(4):
        key("Return", 0.7)
    zoom(470, 370, 900); point((300, 390), (620, 300))


def p3():   # ground into the sections
    cue("d01"); zoom(); at(3.0); menubar(23, 31, (42, 145)); glide(262, 148); click(262, 182, after=0.4); typed("C:\\routes\\hill.xyz", 0.2); key("Return", 0.6)
    typed("C:\\routes\\hill", 0.2); key("Return", 0.5); key("Return", 1.0); zoom(350, 250, 700); hold(0.8); zoom(); click(523, 481, after=0.3)
    cue("d02"); openfile(2); click(711, 535, after=0.3); menubar(341, 33, (362, 51)); click(340, 33, after=0.3); key("Down", 0.3); key("Right", 0.3); key("Return", 0.8)
    typed("C:\\routes\\hill.SEM", 0.2); key("Return", 0.8); zoom(512, 390, 700); click(518, 521, after=0.8, wait=6); zoom(350, 250, 700); hold(1.2); zoom()
    click(523, 481, after=0.8); zoom(512, 300, 900); point((250, 200), (290, 250)); zoom(); click(965, 702, after=1.0)
    end_cue()
    closefile()


def p4():   # the long profile
    cue("e01"); zoom(); at(0.8); newfile(1)
    cue("e02"); menubar(23, 31, (42, 112), (227, 112)); key("Return", 0.8); key("Return", 0.8)
    zoom(420, 300, 900); point((180, 320), (335, 222), (505, 362), dur=1.0); point((60, 200))
    cue("e03"); zoom(); click(*CMD, after=0.2); zoom(400, 560, 800)
    command("POI P1 0 101.2", "POI P2 175 104.6", "POI P3 454 102.6")
    cue("e04"); command("DRO D1 P1 P2", "DRO D2 P2 P3", "DIS R1 -5000", "PAR PA1 D1 D2 R1")
    cue("e05"); command("AXE P1 D1 PA1 D2 P3 FIN", gap=0.8); zoom(400, 330, 900); point((180, 515), (320, 515), (600, 515))
    cue("e06"); zoom(); menubar(402, 33, (421, 154), (677, 154))
    zoom(512, 385, 640); field(555, 263, "0.5"); field(555, 305, "5"); field(555, 347, "5"); field(555, 389, "66"); field(555, 431, "66")
    click(484, 526, after=0.4); zoom()
    cue("e07"); menubar(402, 33, (421, 154)); glide(590, 154); click(601, 171, after=0.3); settle(1.5); zoom(512, 385, 520); point((560, 357), (545, 370))
    cue("e08"); at(2.0); click(514, 423, after=0.4); zoom(); click(*CMD, after=0.2); zoom(400, 560, 800); command("POI P2 175 103.8", gap=0.8)
    cue("e09"); zoom(420, 320, 900); point((335, 290), dur=0.8); zoom(ramp=0.5); menubar(402, 33, (421, 154)); glide(590, 154); click(601, 171, after=0.3); settle(1.5)
    cue("e10"); zoom(512, 385, 520); point((555, 357), (548, 371), (590, 397)); 
    cue("e11"); click(513, 424, after=0.4); zoom(); click(*CMD, after=0.2); zoom(400, 560, 800); command("TAB", gap=1.0); zoom()
    end_cue()
    closefile()


def p5():   # typical section
    cue("f01"); zoom(); at(2.6); newfile(3)
    cue("f02"); zoom(512, 385, 700); click(622, 262, after=0.2); typed("T1", 0.3); click(630, 333, after=0.3); click(383, 411, after=0.1, wait=0.1); zoom(ramp=0.5); settle(1.0)
    cue("f03"); zoom(); click(948, 100, after=0.3); zoom(512, 390, 760); field(332, 305, "3.5"); field(433, 445, "1.5"); field(538, 445, "-4"); click(651, 562, after=0.3); zoom()
    cue("f04"); click(948, 122, after=0.3); zoom(512, 390, 760); field(466, 235, "10"); field(570, 235, "66"); click(593, 576, after=0.3); zoom()
    cue("f05"); click(948, 145, after=0.3); zoom(512, 390, 760); field(481, 214, "10"); field(585, 214, "-66"); click(594, 583, after=0.3); zoom()
    cue("f06"); click(948, 168, after=0.3); zoom(512, 390, 760); field(332, 291, "0.5"); click(651, 520, after=0.5); zoom(); point((200, 330), (380, 420))
    click(948, 398, after=0.4); key("Return", 0.8); click(623, 521, after=0.6)
    end_cue()


def p6():   # banking and the project sections
    cue("g01"); zoom(); openfile(2); click(711, 535, after=0.4); menubar(341, 33, (362, 68))
    cue("g02"); menubar(263, 31, (297, 68)); zoom(512, 385, 700); click(347, 367, after=0.5); click(582, 507, after=0.8)
    cue("g03"); zoom(330, 230, 700); point((200, 219), (290, 219)); zoom(); click(89, 54, after=0.3); key("Return", 0.3); key("Return", 0.3)
    menubar(263, 31, (277, 94)); zoom(380, 260, 760); hold(1.0); zoom(); click(524, 481, after=0.3); click(965, 702, after=0.5)
    cue("g04"); menubar(341, 33, (359, 85)); zoom(512, 300, 760); click(390, 165, after=0.2); typed("0. T1 453.665", 0.5); key("Tab", 0.3)
    cue("g05"); click(792, 334, after=0.4, wait=2); zoom(360, 250, 720); point((300, 92), (250, 182)); zoom(); click(522, 479, after=0.3); click(719, 631, after=0.5)
    cue("g06"); zoom(440, 390, 900); point((467, 372), (250, 376), (700, 366))
    cue("g07"); zoom()
    for i in range(12):
        key("Next", 0.22)
    cue("g08"); zoom(440, 390, 900); point((470, 307), (478, 452), dur=1.0); point((130, 310), (840, 310))
    cue("g09"); zoom()
    for i in range(13):
        key("Next", 0.2)
    point((470, 380), (600, 450))


def p7():   # sight distances and the view from the seat
    click(555, 54, after=0.3)
    cue("h01"); zoom(); at(2.4); menubar(341, 33, (376, 103)); zoom(512, 385, 620); field(565, 334, "15"); at(cue_voice - 0.3); click(508, 505, after=0.5, wait=2)
    click(623, 410, after=0.6, wait=2)
    cue("h02"); zoom(350, 250, 700); point((470, 100), (470, 270), (470, 290), dur=1.0)
    cue("h03"); zoom(); click(524, 481, after=0.3); menubar(126, 31, (147, 102)); zoom(440, 390, 900)
    for i in range(5):
        key("Next", 0.5)
    cue("h04")
    for i in range(6):
        key("Next", 0.45)
    zoom(440, 250, 700); point((440, 135), (270, 420))
    cue("h05"); zoom(440, 390, 900)
    for i in range(7):
        key("Next", 0.5)
    end_cue()


def ends():  # the finished drawing: opening (a..) and close (z01); the project is opened afresh
    global PART
    openfile(2); click(711, 535, after=0.3); menubar(126, 31, (147, 102))
    for i in range(11):
        key("Next", 0.2)
    del frames[:], zooms[:], cues[:]
    cue("a01"); zoom(440, 345, 900); point((440, 430), (270, 440), (640, 440), dur=1.2)
    end_cue()
    first = (frames[:], zooms[:], cues[:])
    PART = "outro"
    del frames[:], zooms[:], cues[:]
    cue("z01"); zoom(440, 345, 900, ramp=0); point((330, 470), (600, 470), (440, 200), dur=1.3); zoom(ramp=2.0); hold(1.2)
    end_cue()
    del cues[:]
    PART = "ends"
    frames[:], zooms[:] = first[0], first[1]
    cues.extend(first[2])
    globals()["cue_start"] = len(frames)
    cue_rest()


def cue_rest():
    global cue_start, cue_voice
    # a01 is filmed and saved: start a02 without ending it again
    done = cues[:]
    del cues[:]
    cue("a02"); cues[:0] = done
    zoom(); menubar(126, 31, (149, 68)); zoom(430, 320, 860); point((345, 225), (330, 240))
    cue("a03"); point((335, 228), (505, 362), dur=1.3)
    cue("a04"); zoom(); menubar(126, 31, (150, 51)); zoom(450, 390, 900); point((250, 420), (600, 330))
    cue("a05"); zoom(); click(341, 33, after=0.4); zoom(300, 150, 640); point((362, 51), (376, 103)); key("Escape", 0.3); zoom()


xdo("mousemove", px, py); settle(0.8)
globals()[PART]()
end_cue()
for w_ in warnings:
    print("WARN", w_)
save()
print("part", PART, "seconds", len(frames) / FPS, "alive", alive())
