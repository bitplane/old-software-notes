# MTcad 2.22: raw notes

How it was run and what it did. The page for users, with its menus in English, is `docs/mtcad.md` in `oldcad`. The file layout is in `format.md`.

## Program and terms

- `mtcw222.exe`, sha256 `f0d52a158b778eac...`, found on DiscMaster. Files inside are from December 1997 to February 1998. It has the program, the manual and an installer.
- Shareware, 4,000 yen a user. 28 days to try it, with nothing locked. A password box, which we left alone.
- It may be passed on unchanged and complete. Except for private passing on without profit, the author wants to be told first.
- The notice MTcadご利用にあたって came up seven times in about ten starts, at or soon after the start. 試用 goes on. All our use was on one day.
- No field for a name, office or date in drawings. The comment in the header stayed empty.

## Running it

- Wine 11 in a new 64-bit prefix, without network, on a hidden display of 1100x800. See `tools/boot.sh` and `tools/app.sh`.
- The language has to be ja_JP.UTF-8. MS Mincho and MS Gothic were replaced with Noto Serif CJK JP and Noto Sans Mono CJK JP through the registry (`tools/font.reg`).
- Installed by hand as the manual says, without the help index. So `？` wasn't tried.
- It crashed once, after the plotter's settings were opened on their second tab and the DXF table's just after. Which of the two did it isn't known.

## Driving it from a script

- `tools/mt.py` clicks menus by their place, and finds boxes by their titles. Typed positions with `*` are exact, so nearly everything goes through those.
- With an A4 frame at 1:100 and Home, x in pixels = 93.5 + X x 914 / 29700, and y = 768.5 - Y x 647 / 21000. At 1:50, half of those sizes.
- Choosing a command that's already active doesn't open its box. A right click does.
- The single line remembers a leader or balloon, and then opens a box after every line.
- Japanese text typed fast loses letters. One letter at a time worked.
- Picking a line needs another snap than F.
- The free curve opens its box again after each curve, and blocks the colour until Esc.
- The Save box shows the "overwrite?" question on top of itself. Return says yes.

## What commands ask

- **二重線** with 包絡 off and 連続: points, right click. The first corner isn't closed. With 包絡 on it's always single, and draws only between points on lines. A free point draws nothing, without a message.
- **包絡**, Ｌ字, 対角指示: a point inside the corner, then one outside.
- **ドア**: base point, face on the opening side, other face. The wall is cut. It becomes four objects in a group.
- **範囲ｺﾋﾟｰ**: two corners, base, target. For ﾐﾗｰ two corners, then two points of the mirror line.
- **角丸め, 面取**: click both lines. With 伸縮 they're trimmed.
- **線分伸縮** with 線分交点: the line near the end to move, then the other line.
- **ｽﾄﾚｯﾁ**: two corners round the ends to move, base, target.
- **分身生成**: pick the group, then the place. The first corner of the group's box lands there.
- **ﾘﾝｸ図 配置**: ﾌｧｲﾙ選択1, scale, angle, OK, place. Right click opens the box for the next one.
- **部品 登録**: file name, two corners, base point.
- **ﾋﾞｯﾄﾏｯﾌﾟ配置**: file, two corners, then left click for the picture's own proportions or right for the box as given.
- **面積**: corners anticlockwise, and the first again. The result is in the message line.
- **ﾌﾟﾛｯﾀ**: two corners of the paper, OK. The file gets the drawing's name and `.plw`, in the program's folder.

- **実体更新**: a copy, picked with the snap "on a line" a little inside its corner, then two corners round the original. With "end", or a typed place, it doesn't take the copy.
- **ｸﾞﾙｰﾌﾟ削除**: the group, then a second click to confirm.
- **要素移動**: the object, base, target.

## Checked

- Every drawing was opened again after a restart. 23 of them were then saved under another name without the small picture, and nothing else in them changed.
- Its DXF of our text drawing was read back in. Letter gaps and vertical writing were lost, the rest came back.
- The area of a trapezoid of 1000 and 2000 by 1000 mm came out as 15000 cm², which is right.
- With one more line in it, `s100.dra` changed in `links.dra` too, when that was opened again. Without it there was a crossed red box.
