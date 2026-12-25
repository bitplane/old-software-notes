# The picture

A small school orchard from above, in feet. A dark green plot with a wooden fence around it, a light blue creek across the top left corner, a twelve-foot gate on the left, and fifteen apple trees in three rows. Each tree is a leafy light green crown with seven apples on it. Apples and name are yellow for Golden Delicious, red for Red Delicious and purple for Winesap. The counts stand in the corner behind the creek, the title is above the fence, and the sizes are below it and on the right. The design, the symbol, the line style and the sizes of the plot are our own.

Zero is the southwest corner of the fence. x goes right, y goes up.

| Part | Place and size |
|---|---|
| Plot | 96 by 72, later 114 by 72 |
| Trees | x = 12, 30, 48, 66, 84 and later 102. y = 12, 36, 60 |
| Places lost to the creek | (12,36), (12,60) and (30,60) |
| Crown | closed smooth curve through 18 clicks, 14 across, with seven holes 2 across, and a disk 11.8 across behind them |
| Creek | smooth curve and an offset of 5, one solid shape |
| Fence | 8-foot lengths, 0.7 thick |
| Gate | left side, y = 18 to 30, 12 wide, opens inward |

| Row | 12 | 30 | 48 | 66 | 84 | 102 |
|---|---|---|---|---|---|---|
| y = 60 | creek | creek | Red | Winesap | Golden | Red |
| y = 36 | creek | Winesap | Golden | Red | Golden | Winesap |
| y = 12 | Golden | Red | Golden | Winesap | Red | Golden |

# The sums

| Question | Sum |
|---|---|
| Width at first | 12 + 4 x 18 + 12 = 96 |
| Width after the stretch | 12 + 5 x 18 + 12 = 114 |
| Depth | 12 + 2 x 24 + 12 = 72 |
| Trees at first | 5 x 3 - 3 = 12, so 3 short |
| Trees after | 12 + 3 = 15 |
| First kinds | 5 Golden + 4 Red + 3 Winesap = 12 |
| All kinds | 6 Golden + 5 Red + 4 Winesap = 15 |
| Between crowns in a row | 18 - 14 = 4 |
| Crown to fence | 12 - 7 = 5 |
| Lost places to the water | 1.3, 5.6 and 9.0 |
| Nearest kept tree to the water | 12.4 |
| Gate swing to the nearest crown | 2.6 |

`geo.py` works these out, and checks that every Red has a Golden next to it in its row or column, every Golden has a Red, and every Winesap has both.

# Sources

- Virginia Tech 426-841, home fruit: at least 18 feet between semi-dwarf apple trees. https://pubs.ext.vt.edu/426/426-841/426-841.html
- Virginia Tech SPES-233, home apples: 16 feet in the row and 24 between rows for semi-dwarf MM.111 and kinds of middling vigor such as Golden Delicious and Winesap. Winesap's pollen is no good, and it needs two other kinds. https://www.pubs.ext.vt.edu/content/dam/pubs_ext_vt_edu/422/422-023/SPES-233.pdf
- Purdue HO-174, chart A: Red and Golden Delicious pollinate each other and Winesap. Winesap pollinates neither. https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-174-w.html
- Iowa State: another kind within 50 to 100 feet.
- No source: the 12 feet to fence and creek, and the 14-foot crown. Both are ours. The 12 feet is half the distance between rows.
