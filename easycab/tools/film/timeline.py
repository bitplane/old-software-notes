"""Framing, narration and live EasyCab actions for the film, in edit order."""

SHOTS = {}


def shot(name, seconds, crop, lines, *actions):
    SHOTS[name] = dict(seconds=seconds, crop=crop, lines=lines, actions=actions)


shot('opening', 19, (0, 241, 308, 175), [
    (0.8, "The packing room has six feet between the walls. I need a drawer for the labels, a door for spare supplies, and a place to stack the paper sacks."),
    (12.0, "I'll make two cabinets alike and leave a little room to fit them."),
], (1, 'move', 48, 300), (5, 'move', 69, 371), (9, 'move', 106, 350),
   (14, 'move', 287, 331), (17, 'move', 296, 349))

shot('new', 7, (14, 16, 826, 466), [
    (0.7, 'I start a new cabinet from the Files menu.'),
], (1.3, 'click', 31, 49), (3.7, 'click', 74, 69), (5.7, 'move', 171, 369))

shot('width', 15, (18, 250, 335, 192), [
    (0.6, 'EasyCab starts at forty-eight inches wide. Under Parameters, I scroll down to Cabinet Width.'),
    (8.0, 'I put thirty-five in the whole-inch box and click Enter.'),
], (1.7, 'click', 171, 369), (2.4, 'click', 171, 369), (5.2, 'click', 77, 371),
   (8.5, 'click', 45, 421), (9.2, 'key', 'Home', 'shift+End'), (9.6, 'type', '35'),
   (12.1, 'click', 154, 421))

shot('back', 11, (18, 250, 335, 192), [
    (0.7, "I add a cabinet back. I'll keep the rails at the top to carry the counter, so I leave the solid top unchecked."),
], (1.8, 'click', 214, 357), (5.9, 'move', 214, 304))

shot('designer', 12, (14, 17, 640, 390), [
    (0.6, 'Cabinet Designer shows me the front. Down here are the outside sizes. Thirty-five wide, thirty-five and a quarter high, and twenty-four deep.'),
], (1.8, 'click', 210, 74), (5.5, 'move', 235, 370), (8.3, 'move', 137, 370), (10.1, 'move', 320, 370))

shot('mullion', 12, (76, 112, 452, 264), [
    (0.6, 'I pick the mullion tool, choose one, and click Enter. That puts an upright in the middle.'),
    (7.9, 'EasyCab puts a divider behind it, so I have two separate bays.'),
], (1.6, 'click', 205, 260), (3.7, 'click', 132, 325), (4.7, 'click', 118, 356),
   (6.8, 'click', 307, 326), (9.5, 'move', 441, 296))

shot('drawer', 12, (76, 112, 452, 264), [
    (0.7, "I'm editing section one on the left. I choose the drawer tool, set the count to one, and enter it."),
], (1.4, 'move', 161, 302), (3.7, 'click', 279, 260), (5.8, 'click', 132, 325),
   (6.8, 'click', 118, 356), (8.6, 'click', 307, 326), (10.0, 'move', 407, 255))

shot('door', 11, (76, 112, 452, 264), [
    (0.6, 'Then I do the same with the door tool. That leaves the small drawer at the top, where I can reach it.'),
], (1.2, 'click', 318, 260), (3.3, 'click', 132, 325), (4.3, 'click', 118, 356),
   (5.9, 'click', 307, 326), (8.5, 'move', 409, 277))

shot('sack-bay', 12, (76, 112, 452, 264), [
    (0.6, 'The first button takes me to section two. I leave that right-hand bay open all the way down for the sacks.'),
], (1.8, 'click', 128, 222), (5.2, 'move', 475, 288), (10.0, 'click', 128, 222))

shot('save-cabinet-open', 9, (76, 112, 960, 545), [
    (0.7, 'I use Save Cabinet As to put this cabinet in the Base library.'),
], (2, 'click', 123, 151))

shot('save-cabinet-name', 11, (355, 196, 682, 345), [
    (0.7, 'I move the box off the front before saving. EasyCab takes a little picture of the cabinet for the wall layout.'),
], (1.2, 'drag', 725, 261, 825, 261), (5, 'key', 'Home', 'shift+End'),
   (5.5, 'type', 'Packer.ecf'), (8.7, 'key', 'Return'))

shot('shell-open', 8, (76, 112, 452, 364), [
    (0.7, 'The Front and Shell view shows the boards behind the face.'),
], (2.4, 'click', 322, 151), (5.2, 'move', 393, 282))

shot('divider', 13, (77, 112, 450, 364), [
    (0.6, 'Here is that divider. The table gives me twenty-three inches across, thirty and an eighth long, and three-quarter-inch stock.'),
], (0.8, 'move', 437, 286), (1.6, 'move', 351, 329),
   (2.6, 'move', 114, 329), (3.1, 'move', 165, 329),
   (3.7, 'move', 174, 328), (4.4, 'move', 208, 329), (5.0, 'move', 234, 329),
   (5.7, 'move', 243, 329), (6.4, 'move', 283, 329), (7.2, 'move', 292, 329),
   (8.1, 'move', 347, 330), (8.9, 'move', 350, 445))

shot('all', 9, (13, 16, 826, 620), [
    (0.6, 'Back on the main screen, All makes the complete cutting list for one cabinet.'),
], (1.0, 'click', 515, 123), (2.2, 'click', 515, 123), (4.7, 'click', 67, 110))

shot('sides', 16, (0, 119, 599, 380), [
    (0.7, 'Look at Side pieces. Two pieces, twenty-three inches wide by thirty-five and a quarter long, in three-quarter-inch oak plywood.'),
    (11.8, "For the pair of cabinets, I'll need four of those."),
], (1.3, 'move', 115, 464), (3.0, 'move', 35, 464), (4.9, 'move', 254, 464),
   (6.5, 'move', 351, 464), (8.8, 'move', 470, 464))

shot('export-open', 9, (13, 16, 925, 512), [
    (0.6, 'Under Files, I send the Cutlist Editor to a text file.'),
], (1.0, 'click', 31, 49), (4.5, 'click', 100, 162))

shot('export-name', 8, (499, 243, 446, 279), [
    (0.7, 'I name the list Packer and save it in Xport.'),
], (2, 'key', 'Home', 'shift+End'), (2.5, 'type', 'Packer.txt'), (6.0, 'key', 'Return'))

shot('project', 11, (13, 16, 860, 552), [
    (0.5, 'Now I need a project for the recess. In Project Manager, the pencil starts a new project.'),
], (1.6, 'click', 85, 74), (5.0, 'click', 621, 332), (8.0, 'click', 680, 538))

shot('wall-open', 8, (0, 0, 875, 575), [
    (0.6, 'I open Wall Designer and choose the Wall tab.'),
], (1.4, 'click', 746, 332), (4.8, 'click', 111, 519))

shot('wall-size', 15, (70, 247, 610, 330), [
    (0.7, "The recess is seventy-two inches wide. I put ninety-six in Height for the wall, and click Enter."),
    (10.6, 'Wall one now shows seventy-two by ninety-six.'),
], (1.7, 'click', 218, 552), (2.3, 'type', '72'), (5.3, 'click', 356, 552),
   (6.0, 'type', '96'), (8.2, 'click', 502, 524), (11.1, 'move', 578, 566))

shot('wall-name', 10, (50, 280, 510, 296), [
    (0.7, 'On the Name tab I call this wall Packing Recess.'),
], (1.6, 'click', 290, 519), (3.3, 'click', 304, 553), (4.3, 'type', 'Packing Recess'),
   (7.9, 'click', 502, 524))

shot('lower-mode', 9, (74, 286, 510, 290), [
    (0.7, 'The cabinets sit on the floor, so I leave Elevations Off checked under Modes.'),
], (1.0, 'click', 246, 519), (4.8, 'move', 349, 552), (7.8, 'move', 550, 524))

shot('library', 13, (505, 257, 340, 360), [
    (0.7, 'From Project Manager I open the cabinet library. Base is where I saved our cabinet.'),
], (1.0, 'click', 550, 524), (3.9, 'click', 696, 332), (7.6, 'double', 683, 365))

shot('pick', 11, (459, 15, 335, 485), [
    (0.6, "I pick Packer from the list. There's the front again, with the open bay on the right."),
], (1.7, 'drag', 779, 447, 779, 479), (3.7, 'click', 675, 428),
   (7.6, 'move', 681, 125))

shot('first', 13, (0, 18, 812, 560), [
    (1.3, 'I close the preview, the library, and the manager, then click Place.'),
    (8.0, 'The first cabinet starts at the left.'),
], (2.2, 'click', 727, 36), (3.1, 'click', 779, 314), (4.2, 'click', 779, 287),
   (6.0, 'click', 752, 524), (9.8, 'move', 73, 347))

shot('first-space', 6, (425, 383, 378, 194), [
    (0.7, "There's thirty-seven inches of floor left."),
], (1.2, 'move', 521, 565), (4.9, 'move', 752, 524))

shot('fit-prompt', 14, (0, 252, 1104, 328), [
    (0.6, 'I click Place again. EasyCab offers to stretch this one to fill the space.'),
    (7.6, 'I tell it no. I want the second cabinet the same as the first.'),
], (1.5, 'click', 752, 524), (8.1, 'click', 760, 537), (11.6, 'click', 111, 519))

shot('gap', 10, (0, 241, 308, 175), [
    (0.7, 'Now the two cabinets take up seventy inches. See that strip between the second case and the wall?'),
], (1.5, 'move', 141, 344), (5.5, 'move', 286, 344))

shot('two-inches', 8, (426, 384, 372, 192), [
    (0.7, 'Lower Wall shows two inches left for fitting the pair.'),
], (1.7, 'move', 512, 566), (6.5, 'move', 550, 524))

shot('project-save', 10, (523, 243, 370, 370), [
    (0.7, 'I call the project Packing Counter and save it from Project Manager.'),
], (1.0, 'click', 550, 524), (2.6, 'click', 673, 361), (3.1, 'key', 'Home', 'shift+End'),
   (3.6, 'type', 'Packing Counter'), (6.7, 'click', 619, 307), (8.1, 'click', 680, 362))

shot('project-name', 11, (504, 247, 436, 270), [
    (0.7, 'The project file goes in Projects. It keeps the wall sizes and the positions of the two cabinets.'),
], (1.4, 'double', 680, 350), (3.4, 'click', 620, 461),
   (4, 'key', 'Home', 'shift+End'), (4.5, 'type', 'Packing.ecp'), (8.2, 'key', 'Return'))

shot('project-open', 12, (13, 16, 924, 542), [
    (3.1, 'I open it again to make sure both cabinets are there.'),
], (0.9, 'click', 779, 287), (2.1, 'key', 'alt+F4'), (3.4, 'click', 85, 74),
   (4.8, 'click', 646, 332))

shot('project-load', 6, (503, 246, 433, 271), [
    (0.7, 'In Projects, I open Packing.'),
], (1.8, 'click', 568, 366), (3.8, 'click', 883, 462))

shot('project-list', 8, (588, 245, 213, 250), [
    (0.8, 'The project calls up the same cabinet file twice.'),
], (1.2, 'move', 725, 416), (5.8, 'shot', 'project-manager-reopened'), (7.0, 'click', 746, 332))

shot('ending', 17, (0, 241, 308, 175), [
    (0.7, 'There are the two drawers within reach, and a full opening beside each door.'),
    (8.5, "The cases and the cutting list are settled. I've still got those two inches to work with when I fit the counter."),
], (1.1, 'move', 53, 295), (5.0, 'move', 239, 340), (9.4, 'move', 285, 359),
   (14.2, 'move', 322, 365))
