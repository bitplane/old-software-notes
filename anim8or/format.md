# The .an8 format (Anim8or 0.9), from files saved by the program

Plain ASCII text, CRLF or LF. `name { arguments children }`; arguments are numbers, "strings" (backslash escaped), L"wide strings" and ( tuples ); /* comments */.
Reader: `tools/an8.py` (parses every file in ../testdata).

Top level, in order: `header{version{"0.9"} build{"2005.01.29"}}`, `environment{grid{1 10 50 50} framerate{24}}`, `texture{}`..., `object{}`..., `figure{}`..., `sequence{}`..., `scene{}`...

## Components (inside object "name")
Common: `name{"sphere01"}`, `base{origin{(x y z)} orientation{(x y z w)}}` (quaternion; `base` or a part is LEFT OUT when zero/identity), `material{"name"}` (`" -- default --"`).
Object materials are `material{}` chunks directly in the object, before the components.
- `sphere{diameter{40} longlat{12 8}}` or `geodesic{2}`
- `cube{scale{40 40 40} divisions{1 1 1}}`: scale is the full edge length, origin is the centre
- `cylinder{length diameter topdiameter longlat capend{} capstart{}}`: origin is the start end; a missing cap chunk = open end
- `mesh{smoothangle{45} /* N points, N faces, N uvCoords */ materiallist{materialname{..}} points{(x y z)...} texcoords{(u v)...} faces{...}}`
  Each face: `corners flags material -1 ( (point texcoord) ... )`. flags 4 = corners carry a texcoord index; 1 = point only `(5)` (seen on a filled spline). The `-1` is unexplained. Points are relative to the origin. No normals are stored.
- `subdivision{...}`: a mesh plus `working{2} divisions{3}`
- `pathcom{extendable{} bezier{closed{} knot{(pos) (handle out) (handle in) corner{}}...}}`: handles relative to the knot; `extendable`, `closed`, `corner` optional
- `textcom{string{L"Ab8"} typeface{"Arial"} size{100}}` (Bold/Italic not tried)
- `group{ ... components }`: the group has its own origin; children's origins are relative to it
- `modifier{name base length diameter segments{10} method{modifier "taper" parameter{"taper" 0}} <bound component>}` (child origin seems to stay in object coordinates; unverified)

## Materials and textures
`material{"red" surface{rgb{224 224 224} /* no longer used */ lockambiantdiffuse{} ambiant{rgb{255 0 0} factor{0.3}} diffuse{rgb{..} factor{0.7} texturename{"check"} textureparams{blendmode{decal} alphamode{none}}} specular{rgb{255 255 255} factor{0.2}} alpha{127} phongsize{32}}}`
`alpha` 0..255 is opacity, left out when opaque (dialog "Trans" 1). The spelling "ambiant" is the program's.
`texture{"check" file{"C:\\a8\\check.bmp"}}`: the picture is referenced by full path, not embedded.

## Figure, sequence, scene
`figure{"figure01" bone{"root" length{10} bone{"bone02" length{30} sphere{..} bone{"bone01" length{20} dof{"Z" min default max} namedobject{"object01" name{"namedobject01"} material{..}}}}}}`
A bone with no `dof` cannot turn. Children nest.
`sequence{"sequence02" figure{"figure01"} frames{40} jointangle{"bone01" "Z" track{floatkey{12 45 10 10 "S"}}}}`: key = frame, degrees, two tangent numbers, kind (S = smooth).
(One save straight after Bones > Key Selected Bones gave `floatkey{0 0 10 10 "S"}` although the track showed the key at frame 12; unexplained.)
`scene{"scene01" frames{72} groundgrid{1} shadowbias{0.001} background{153 153 153} camera{"camera01" loc{(150 100 200)} orientation{(quaternion)} fov{60} number{1}} figureelement{"efigure01" "figure01" loc{(0 0 0)} castshadow{} receiveshadows{}}}`
