# Checklist (t = tried and seen on screen, c = from the code or the program's texts, o = open)
## Start
- [t] CP/M Plus, Vectoria disk in A, `vectoria`, title, a key; "inserer la disquette Vectoria" when run from B.
## Keys (input routine at &452A in VECTORIA.COM)
- [t] arrows (step 10), Return, 1-9 = menu row (title row = 1), 0 = fin, i = front view centre, k = top view centre.
- [c] o = side view, l = near the arrows; + and - change the step; space and capital X select; codes 8-11, X, Z look like the joystick.
## Menus
- [t] creat: point ("Point", "Coord Y"), recta, ellip, polyg (3 points, OK, "Coordonnee < Y >", open line), revol (profile, OK, repetitions
  2 to 6 by 1, angle 0 by 5, turns about Z), annul, eleva. [t] joint: lights a box "joint", asks a new origine. [o] second rectangle.
- [t] outil: obser horiz (45, step 5), persp; [o] verti, paral. flip: menu flipX flipY flipZ fl.XY fl.XZ fl.YZ; flipX mirrored BOXRT.
  destr ("Confirmation", o empties). optim on RECT1: 8 points before and after. objet: copie ("Objet Depart non vide", OK, "Objet Arrivee
  vide", -> 2, OK); empty source refused; [o] nuobj, effac.
  arete: creat and effac show prompts and an OK box; marker seen once at a corner; [o] no edge was made or erased with Return, OK or <- ->.
- [t] trans (box 0, step 15), rotat (0, 5 deg), elast (1.0, x1.2), zoom (1.0, x1.2): <- -> change, Return on the box applies.
- [t] affic: G.ecr, scene (rows nouve place effac objet impri, box; place put a copy at the pointer). [o] 4vues, nouve, effac, objet.
- [t] impri: asks (o/n), answered n. [o] <- -> in the main menu.
- [t] disk: charg, sauve (no confirmation), quit (o/n, returns to A>).
## Added while filming (29 Dec)
- [t] revol all the way round: 12 steps, 360 degrees (72 presses). obser: verti 45 to 65 (60 and 75 also tried), paral undoes persp. affic: 4vues brings the four views back.
- [t] zoom twice by 1.2, then G.ecr. In `scene`, `place` moved the one object; lines drawn over each other cancel out there, so a narrow stem loses its lines.
- [t] Several shapes (revol, ellip, recta + eleva) in one object: saved and loaded again as BIRDBATH, 111 points, 174 edges.
