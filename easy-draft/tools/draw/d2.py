s.new(); s.color(3)
s.circ(1); s.at((96,112),(144,112)); s.circ(1); s.at((240,112),(272,136)); s.circ(1); s.at((400,144),(400,64)); s.color(18); s.circ(1); s.at((400,144),(416,144)); s.color(13); s.at((64,320),(128,320)); s.done('circles'); shot('1')
s.new(); s.color(10)
s.circ(2); s.at((112,144),(160,144),(112,96)); s.circ(2); s.at((272,144),(272,96),(224,144)); s.circ(2); s.at((432,144),(400,144),(432,176)); s.circ(2); s.at((144,320),(208,272),(80,272)); s.circ(2); s.at((400,320),(464,336),(400,384)); s.color(12); s.at((512,400),(576,400)); s.done('arcs'); shot('2')
s.new(); s.color(7)
for i,w in enumerate(['WALLS 4','WALLS 6','BOARD 1','BOARD 3']):
    s.option('WALLS'); s.asks(); s.choose(w); time.sleep(.6); s.ready(); s.at((64,80+48*i),(224,80+48*i)); s.at((288+64*i,80),(288+64*i,224)); s.at((64+128*i,288),(128+128*i,336)); s.at((160+128*i,432),(96+128*i,384))
s.option('WALLS'); s.asks(); s.choose('SINGLE'); time.sleep(.6); s.ready(); s.done('walls'); shot('3')
