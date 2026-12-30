"""The narrator's lines. python3 lines.py  speaks each into voice/NAME.wav and writes voice/len.json."""
import json, os, subprocess, wave
L = dict(
 open="Our school bus stops at the end of the lane, and the wind comes straight down the road with it. So I'm putting up a little shelter for the children to wait in.",
 name="This is Mini Cad seven, for Windows, from nineteen ninety seven. It's the demonstration copy. It does everything but save, export and print.",
 scale="First thing, the scale. Page menu, Scale. A quarter inch to the foot will do for a building.",
 grid="Then the grid. Control eight. I want the pointer catching on every foot, and a line at every foot, so I can count squares.",
 layer="Walls take their height from the layer. So under Organize, Layers, I give this one seven feet.",
 thick="Now the wall tool. The little button up top is where you tell it how thick. Four inches, for studs and boards.",
 walls="Start at the front corner. Five feet back, eight feet across, and five to the front again. Double click, and it stops.",
 front="The front stays open. Nobody wants a door to fight with when the bus is honking.",
 trouble="Now here's the trouble. The wind comes from the west, so that left wall has to stop it. It also stands square between the bench and the bus.",
 window="So it needs a window. Control R opens the resources, and the tool kit that came along has drawers full of them.",
 folder="Down through the folders. Architecture, then doors and windows, then the residential windows.",
 hung="A plain sash window will do. Two feet wide, three foot ten high. The Import button puts it in my drawing.",
 choose="Then I find it again in my own drawing, and press the little arrows. That's how you tell it which one you mean.",
 place="Press A, and grid snap is off. Point between the two lines of the wall, click, and click again. The wall opens up for it.",
 floor="A floor next. A rectangle inside the walls, then Model, Floor. Four inches thick, with the top of it at ground level.",
 bench="And a bench along the back. Another rectangle made into a floor, only this one sits sixteen inches up. That's right for short legs.",
 roof="For the roof I draw a rectangle a foot bigger all around, and pick Roof from the Model menu.",
 roofnum="Seven feet high at the hinge, eight degrees of slope, four inches thick.",
 axis="It asks for the line to hinge on. That's the back wall. Then it asks which side is high, and I say the front, so the rain runs off behind.",
 pan="Now for the bus. The road's out past that window, so I push the paper over with the hand.",
 bus="A plain box will do for a bus. Twenty feet long and eight wide. Control E stands it up, and I give it ten feet.",
 sight="Before I trust that window, I'll draw a line. From where the little one sits, through the window, and on out.",
 sightres="It runs right into the side of the bus. That's on paper, anyway.",
 set3d="This program can do better than paper. Under View, I pick the three D view. You draw from where your eyes are toward what you're looking at.",
 heights="It asks how high the eyes are. Three and a half feet, for a small child on that bench. And I ask for a normal perspective.",
 look="And there's the inside of my shelter, about the way the child will see it. All in wire, so far.",
 shaded="View, Rendering, Shaded Solid. Now the sides are solid, so you can tell a wall from the sky.",
 seen="The window runs off the screen, so I pull the picture down to see more of it. There's the bus, right through the glass. That'll do.",
 iso="Now let's stand back and look at the whole thing. View, Standard Views, Right Isometric. It keeps the shading.",
 iso2="Walls, roof, bench and window, and the bus waiting out in the road. It's all drawn to size, so I can count my lumber from it.",
 end="Three walls, one window, and a dry place to wait. Now I'd better go see about the boards.",
 tail="This copy won't save, so the sizes go down on paper. Eight feet across, five deep, seven at the walls, and a window two feet wide on the bus side.",
)
if __name__ == '__main__':
    os.makedirs('voice', exist_ok=True)
    say = '~/oldcad-data/shared/voice/speak'
    ln = {}
    for k, t in L.items():
        f = f'voice/{k}.wav'
        if not os.path.exists(f): subprocess.run([say, f, t], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        w = wave.open(f); ln[k] = round(w.getnframes() / w.getframerate(), 3)
    json.dump(ln, open('voice/len.json', 'w')); print(len(ln), 'lines', round(sum(ln.values())), 's')
