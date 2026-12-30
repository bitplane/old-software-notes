# A two-step plant stand: plan

Reason: pots of herbs by the kitchen door shade each other in one row; a two-step stand lifts the back row.
Sizes (inches): 20 wide, 24 deep, 18 high; each step 9 up and 12 deep. No mouse in this program: keys are shown beside the picture.

## boot: A two-step plant stand

Pots of herbs in one row by the kitchen door, and the back ones don't get no sun. So I'm having a stand built, two steps, to lift the back row up.

Keys and waits: `w:4`

## start: 3D Studio, 1987

This here is Three D Studio, from Cobra Soft, for the Amstrad C P C, from nineteen eighty-seven. You start it from BASIC with run, quote, three d.

Keys and waits: `t:run"3d w:1 ret w:2`

## menu: First menu

It's a French program, so the menus talk French. I'll tell you what they say. That top line says make a new object.

Keys and waits: `w:34 ret w:13`

## max: How big?

It asks how big a thing you've got in mind. Twenty sides, forty edges, thirty corners is more than plenty.

Keys and waits: `w:2 ret w:6`

## bar: Points, by coordinates

Now, there ain't any pencil in this thing. You give it corners by the numbers, then tell it which corners make a side. Over to Points, and pick coordinates.

Keys and waits: `w:2 right w:2 right w:2 ret w:6 w:2 ret w:8`

## a: Point a: the front foot

I'll draw one side of it first, like you're standing alongside. Point A. That's the bottom corner under the low step. Nothing, nothing, nothing.

Keys and waits: `t:a w:.6 ret w:2 t:0 w:.6 ret w:2 t:0 w:.6 ret w:2 t:0 w:.6 ret w:2`

## b: Point b: the back foot

It goes two foot deep along the floor. So b is twenty-four inches over.

Keys and waits: `t:b w:.6 ret w:2 t:0 w:.6 ret w:2 t:24 w:.6 ret w:2 t:0 w:.6 ret w:2`

## c: Point c: back top

Eighteen inches high at the back. That's c.

Keys and waits: `t:c w:.6 ret w:2 t:0 w:.6 ret w:2 t:24 w:.6 ret w:2 t:18 w:.6 ret w:2`

## d: Point d: top step, front edge

The top step is a foot deep, so d is at twelve.

Keys and waits: `t:d w:.6 ret w:2 t:0 w:.6 ret w:2 t:12 w:.6 ret w:2 t:18 w:.6 ret w:2`

## e: Point e: low step, back

Drop nine inches to the low step. That one is E.

Keys and waits: `t:e w:.6 ret w:2 t:0 w:.6 ret w:2 t:12 w:.6 ret w:2 t:9 w:.6 ret w:2`

## f: Point f: low step, front

And out to the front edge, f.

Keys and waits: `t:f w:.6 ret w:2 t:0 w:.6 ret w:2 t:0 w:.6 ret w:2 t:9 w:.6 ret w:2 s:p1`

## trans: Copy by translation

That's one side. I don't aim to type the other one. This'll make a point that's a copy of another, moved over. Translation, they call it.

Keys and waits: `w:2 esc w:5 down w:2 down w:2 down w:3 ret w:6`

## vector: Move by 20, 0, 0

Move it twenty inches my way, and none the other ways. That's the width of the stand.

Keys and waits: `t:20 w:1 ret w:3 t:0 w:1 ret w:3 t:0 w:1 ret w:4 ret w:5`

## gh: g from a, h from b

Then it's just, g is a copy of a. h is a copy of b.

Keys and waits: `t:g w:.6 ret w:2 t:a w:.6 ret w:3 t:h w:.6 ret w:2 t:b w:.6 ret w:3`

## ijkl: i, j, k, l

And right on down to l. That's twelve corners, and I only had to figure six of them.

Keys and waits: `t:i w:.6 ret w:2 t:c w:.6 ret w:3 t:j w:.6 ret w:2 t:d w:.6 ret w:3 t:k w:.6 ret w:2 t:e w:.6 ret w:3 t:l w:.6 ret w:2 t:f w:.6 ret w:3 s:r1`

## faces: Faces

Now the sides. Back out, over to Faces, and make a face.

Keys and waits: `esc w:4 esc w:4 left w:2 left w:2 ret w:6 ret w:6`

## face1: Face 1: a b c d e f

You spell it out, going round the corners. a, b, c, d, e, f. It puts the edges in for you.

Keys and waits: `t:abcdef w:1 ret w:7`

## face2: Face 2: g h i j k l

The other side, same way, g through l.

Keys and waits: `t:ghijkl w:1 ret w:7`

## face5: Bottom, back, top step

Then the bottom, the back, and the top step.

Keys and waits: `t:abhg w:1 ret w:7 t:bcih w:1 ret w:7 t:cdji w:1 ret w:7`

## face8: Riser, low step, front

The riser under it, the low step, and the front. Keep going round in order, or you get edges you never asked for.

Keys and waits: `t:dekj w:1 ret w:7 t:eflk w:1 ret w:7 t:fagl w:1 ret w:7 s:r4`

## count: The tally

Eight sides, eighteen edges, twelve corners. It keeps the tally up top.

Keys and waits: `w:3`

## save: Save first

Before I look at it, I save it. Back out to the big menu, pick save, and I'll call it stand.

Keys and waits: `esc w:4 esc w:4 esc w:8 ret w:8 ret w:3 t:stand w:2 ret w:4 s:u2`

## save2: STAND.OBJ

Always save first. Drawing it centered moves your numbers around.

Keys and waits: `ret w:11`

## persp: Perspective drawing

Now then, a perspective drawing. It's already set to leave out the lines you couldn't see. Tell it go, and watch.

Keys and waits: `ret w:9 s:u4 ret w:1`

## draw: Drawing, edge by edge

It works out what's in front of what, one line at a time.

Keys and waits: `w:46 s:u6`

## seen: Two steps

Well, look at that. Two steps.

Keys and waits: `w:3`

## letter: Where is point j?

Type a point's letter and it shows you where that corner is. There's j, the near corner of the top step.

Keys and waits: `w:1 t:j w:5 s:pj`

## dotted: Hidden edges dotted

Once more, with the hidden edges dotted. That way the man building it knows what's back there.

Keys and waits: `ret w:6 ret w:8 up w:2 right w:2 down w:2 s:v1 ret w:1`

## dotdraw: Hidden edges dotted

There's the inside of it, in dots. The back and the bottom, all there.

Keys and waits: `w:46 s:v2`

## conic: True perspective

Now true perspective, the way your eye sees it, with the far end drawn smaller. That one's for showing folks.

Keys and waits: `ret w:6 ret w:8 up w:2 up w:2 right w:2 down w:2 down w:2 up w:2 left w:2 down w:2 s:w1 ret w:1`

## condraw: True perspective

Seen mostly from the side, this one.

Keys and waits: `w:40 s:w2`

## proj: Flat views

Now what he'll build from. The flat views, all three, with the hidden lines dotted.

Keys and waits: `ret w:6 down w:3 ret w:10 s:x1 ret w:6 s:x2 down w:2 down w:2 s:x3 ret w:1`

## projdraw: Flat views

One view after the other, all to the same size, so he can lay a rule on them.

Keys and waits: `w:74 s:x4`

## views: 24 deep x 18 high x 20 wide

Upper right is the side with the steps. Down under it, you're looking straight down. Upper left is from the end. Two foot deep, eighteen high, twenty wide.

Keys and waits: `w:4`

## anim: Animation

Here's what I didn't expect out of a machine this small. Animation. It'll walk the stand around for you.

Keys and waits: `ret w:6 s:y0 down w:2 down w:2 down w:2 down w:2 down w:2 s:y1 ret w:60 s:y2`

## axes: Oz, 360 degrees, 18 pictures

Turn it about the upright axis, all the way around, in eighteen pictures.

Keys and waits: `ret w:8 s:y3 ret w:8 s:y4 up w:1.5 up w:1.5 up w:1.5 w:3 s:y5 ret w:12 s:y6`

## aset: conique

It remembered I like true perspective. So, go.

Keys and waits: `w:2 s:y7 ret w:5`

## calc: Calculating

It figures every picture ahead of time, and it ain't quick. You could go feed the chickens.

Keys and waits: `w:600 s:c1 w:330 s:c2`

## warn: Work on a copy of the disk

One thing to know. While it's figuring, it chews up its own program disk. So work from a copy. The turning stand goes on a data disk.

Keys and waits: `disk:data.dsk w:2 ret w:20 s:d1`

## yes: Play it now?

Then a good copy goes back in, and yes, I want to see it.

Keys and waits: `disk:fresh.dsk w:3 s:d2 ret w:60 s:d3`

## play: The turning stand

And there she goes. Round and round. It's got a back to it, and both sides match. I never drew a one of those pictures.

Keys and waits: `ret w:3 s:d4 w:3 s:d5 w:12 s:d6`

## end: A two-step plant stand

Two nine inch steps, a foot deep apiece, twenty inches wide. I'll hand him the flat views and let him go cut boards.

Keys and waits: `w:8 s:d7`
