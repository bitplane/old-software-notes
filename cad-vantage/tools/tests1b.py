key('Escape'); fresh(); val('plotscale',100)
# colours: every one of the 48 in the box, 8 across
for r in range(6):
    for c in range(8): setl(c=(c,r)); L((5+16*c,90-15*r),(17+16*c,90-15*r))
setl(c=(0,5)); done('03COLORS','the 48 basic colours of the colour box, in the same rows and columns')
