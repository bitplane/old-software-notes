#!/usr/bin/env python3
"""The last part (lines 26-30), from the saved file: one window, tilt, zoom. Run inside tools/box, after take.py."""
import os
H = os.path.abspath(os.environ.get('W', '.'))
exec(open(H + '/scripts/take.py').read().split('def build')[0])
boot(); sh('load.sh', 'stacker.emd'); click(162, 51); click(620, 408); key('End', 'shift+Home'); typed('10'); key('Tab'); move(440, 300); time.sleep(3)
rec = sp.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'x11grab', '-draw_mouse', '1', '-framerate', '30', '-video_size', '1024x768', '-i', ':359',
                '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv444p', '-copyts', H + '/film/raw2.mkv'], stdin=sp.PIPE)
try:
    time.sleep(1.5); cam(*FULL, .1)
    say('26'); part(.1); click(132, 30, after=.4); click(156, 101, after=.6); move(262, 101, .4); click(292, 119, after=.8); cam(400, 300, 860)
    say('27'); part(.02); click(230, 240, 3, dur=.8); cam(430, 300, 860); move(723, 265, 1.0); part(.4)
    for f in (.55, .72, .9): part(f); click(723, 265, dur=.2, after=.15); move(738, 290, .25)
    say('28'); move(625, 250, .6); x('mousedown', 1); time.sleep(.2); move(890, 250, .8); x('mouseup', 1); time.sleep(.2)
    part(.2); click(60, 145, 3, dur=.8); part(.45); click(132, 30, after=.3); click(148, 76, after=.5); move(262, 76, .4); click(264, 178, after=.8); cam(*FULL); part(.8)
    click(132, 30, after=.3); click(148, 119, after=.5); move(245, 119, .3); click(255, 136, after=.3); move(800, 650, .8); cam(0, 0, 0, .1)
    say('29'); say('31'); say('32'); say('30'); time.sleep(free - time.time() + 2.5); shot('L30')
finally:
    rec.communicate(b'q', timeout=60); json.dump(log, open(H + '/film/take2.json', 'w'))
sh('kill.sh'); sh('stop.sh')
