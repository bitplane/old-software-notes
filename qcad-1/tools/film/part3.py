# the clean finished drawing, not part of the recording
xdo('mousemove', 860, 420)
icon(173,83, after=1.5)        # redraw
settle(1.5, 1.5).save('%s/final.png' % (OUT if not REHEARSE else W + '/sh'))
