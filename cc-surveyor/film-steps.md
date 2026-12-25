# How the film was made

The work was done by keys in the real program, at hand speed, in one go from the empty screen to the finished plot. `tools/film/drive.txt` has all of it. The program is unchanged and the PC has the real date. DOSBox-X ran at 25000 cycles.

The recording follows the voice. The commands wait for the sentence they belong to, so the picture and the words fit without moving anything afterwards. Between sentences the work is shown up to three times as fast. "Cut" is work that's done but left out.

Set beforehand, off camera, and kept by the program: the folder for surveys and DXF files, the plotter (Hewlett Packard, many pens), and the Lines toggle.

| Line | What's done | Voice, s | Starts at |
|---|---|---|---|
| a1 | the finished plot, still | 11.2 | 0:00.8 |
| a2 | the empty screen after the title, then the menus File, Cogo and Road/lot | 8.9 | 0:13.5 |
| a3 | File > Capacity, which says 99 MAXIMUM POINTS | 5.8 | 0:23.4 |
| b1 | the layer name at the bottom right, close up. Settings > Set cur layer, BOUNDARY | 9.8 | 0:29.9 |
| b2 | Settings > reName layers: EASEMENT becomes FENCE, UTILITY becomes POSTS, OK. Settings > linetYpes: FENCE, the second line | 6.2 | 0:40.7 |
| c1 | Cogo > Traverse: 1, 1000, 1000 | 9.7 | 0:48.8 |
| c2 | F1 for the list of angle codes, close up, until the line is over | 11.9 | 0:59.5 |
| c3 | 1, 10.30, 104.5, 2 | 10.0 | 1:12.3 |
| c4 | -, 58, 190, 3, 4 | 11.6 | 1:23.1 |
| c5 | 0, Return for the bearing, 322.4, 5 | 2.2 | 1:35.9 |
| c6 | F10, hold, Escape | 2.2 | 1:38.5 |
| c7 | 2, 14.15, 284.7, 6. F10, with side 5-6 off the edge, Home, Escape. 3, 31.20, 172.3, 7. 4, 81.49, 421, 8. F10, Home | 8.0 | 1:41.3 |
| c8 | the corner at 1 and 8, close up, then Escape. Cogo > Inverse 8, 1 | 11.3 | 1:51.6 |
| c9 | Edit > Delete points 8, 8. Cogo > Inverse 7, 1, which draws the line. F10, Escape. Cut: Alt-L, lines off | 6.7 | 2:06.0 |
| d1 | Cogo > Area. Cogo > Inverse 1, 2, -3, 4, 5, 6, 7, 1 | 10.3 | 2:16.7 |
| d2 | F4, hold | 11.1 | 2:30.1 |
| e1 | F10, hold, Escape. Cogo > Inverse 1, 2, -3, 4, 5, 1, and F4 | 13.7 | 2:42.8 |
| e2 | the area, held. Cut: Alt-L, lines on. Settings > Set cur layer, FENCE | 8.0 | 2:57.8 |
| e3 | Road/lot > area/Rotate: 1, 5, code 5, from 5 to 6 | 12.4 | 3:07.0 |
| e4 | 34970, 9 | 3.1 | 3:21.5 |
| e5 | F10, closer to corner 5 and the new point 9, Escape. Cut: Settings > Set cur layer, POSTS | 8.8 | 3:26.3 |
| f1 | Utility > Station line: 1, 0, code 5, from 1 to 9, A, 25, 523.4, 0, 0, 25, 11 | 9.4 | 3:36.7 |
| f2 | F10, closer to the end of the fence, Escape | 7.5 | 3:47.1 |
| f3 | Alt-P, with the P that appears at the bottom, close up. Utility > Radial stakeout | 8.0 | 3:56.1 |
| f4 | 1, 2, 11 to 30, 600 | 10.7 | 4:04.9 |
| g1 | Cut: Cogo > Area, Alt-L, lines off. Cogo > Inverse 1, 2, -3, 4, 5, 9, 1 and F4. Cogo > Inverse 1, 9, 6, 7, 1 and F4 | 5.2 | 4:16.4 |
| g2 | both areas on the screen, still | 6.8 | 4:24.1 |
| h1 | File > Save, FIELD. Modules > Plot, Escape at the question about saving again | 10.9 | 4:32.1 |
| h2 | F10, closer to point 3, Escape. Settings > Change layer, CONTROL, 3 to 3. Plot > Layer display, CONTROL off. F10 | 7.1 | 4:47.7 |
| h3 | Plot > Scale 80. Plot > Origin/plot size, A, Page Down three times, space bar. Plot > plot to File, Y | 8.8 | 4:58.4 |
| h4 | File > Save ccc file, FIELD. File > Save dxf file, Object, 2 decimals, FIELD. F10 and Home, closer to the curve, then all of it | 12.8 | 5:09.1 |
| h5 | the finished plot, still | 4.3 | 5:23.7 |
| h6 | closer to the gate post, along to the end of the fence, then all of it | 8.3 | 5:28.8 |

The voice speaks for 282 s. The film is 5:46 long, with a 4 s end card.

## Left out

- The title screen. It has a private person's name and address on it.
- The folder's name. The program shows it in a grey box at the bottom left while it saves, so the picture is cut off just above the bottom bar for those moments. `cut.py` says so if it ever gets in.
- Switching the Lines toggle and the current layer between jobs.

## The picture

- The text screen is 720x400 dots and the plot 640x480. Both are doubled and stand in the middle of 1920x1080, with their top edge 60 dots down. The change between them is a fade of a third of a second.
- Close-ups are cut from the same pictures. In the plot they glide. On the text screen they fade, because letters gliding past flicker: in the first cut some places went light and dark 5 to 10 times a second.
- Boxes that open and close quickly are better not shown close up. In b2 the picture goes back to full size in between.
- The menus answer to the capital letter in an item's name. Walking down a menu with the arrow key looks restless when it's sped up.
