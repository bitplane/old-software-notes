begin(); // text
say(v.CreateText(1, 1, "Plain"), v.SetTextHgt(0.5), v.CreateText(1, 2, "Half"));
v.SetTextHgt(0.25);
say("font", v.SetTextFont("Arial", 0.25, 400, 0, 0, 0, 0), v.CreateText(1, 3, "Arial"));
v.SetTextFont("Arial", 0.25, 700, rgb(255,0,0), 0, 0, 0); v.CreateText(1, 3.5, "Bold red");
v.SetTextFont("Arial", 0.25, 400, rgb(0,0,255), 1, 0, 0); v.CreateText(1, 4, "Italic blue");
v.SetTextFont("Arial", 0.25, 400, 0, 0, 1, 0); v.CreateText(1, 4.5, "Underline");
v.SetTextFont("Arial", 0.25, 400, 0, 0, 0, 1); v.CreateText(1, 5, "Strikeout");
v.SetTextFont("Times New Roman", 0.25, 400, 0, 0, 0, 0); v.CreateText(1, 5.5, "Times");
v.SetTextFont("Arial", 0.25, 400, 0, 0, 0, 0);
say("angle", v.SetTextAngle(30), v.CreateText(1, 6, "Angle 30"), v.SetTextAngle(90), v.CreateText(4, 6, "Angle 90"), v.SetTextAngle(0));
say("orient", v.SetTextOrient(90), v.CreateText(5, 6, "Orient"), v.SetTextOrient(0));
say("width", v.SetTextWidth(2), v.CreateText(1, 8, "Wide"), v.SetTextWidth(0.5), v.CreateText(1, 8.5, "Narrow"), v.SetTextWidth(0));
end("text");
begin(); // justification: a point at each place
v.SetTextFont("Arial", 0.25, 400, 0, 0, 0, 0);
for (i = 0; i < 12; i++) { var r = v.SetTextJust(i); v.CreatePoint(3, 1 + i * 0.7); say("just", i, r, v.CreateText(3, 1 + i * 0.7, "J" + i)); }
end("justify");
begin(); // fills
for (i = 0; i < 9; i++) { var x = 1 + (i % 3) * 2, y = 1 + Math.floor(i / 3) * 2; v.CreateRect(x, y, x + 1.5, y + 1.5); var id = v.GetLastElem(); say("fill", i, id, v.SetFillType(i), v.CreateFill(id)); }
end("fills0");
