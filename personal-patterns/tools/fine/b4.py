from piece import *
for i in xdo('search', '--name', '^Drawing instructions$').split(): xdo('windowraise', i); xdo('windowactivate', i)
time.sleep(0.5); click(464,440); time.sleep(0.8); print(titles()); click(306,570); time.sleep(1.5); print(titles())
if has('Pattern changed'): key('alt+n'); time.sleep(1.0)
def blouse(name, clicks, **kw):
    click(272,219); time.sleep(0.8)
    for c in clicks: click(*c); time.sleep(1.0)
    to_drawing(name, (664,428), **kw)
blouse('dressshirt-fitted-collar', [(272,291), (565,525)], add_zoom=446)
blouse('blouse-loose-tucks-front', [(272,237), (561,459)])
