# reopen.py asc|dee : in a fresh session, open CHOIR in that format and keep a picture of it (not in the film)
import sys
from film import *
import film
h = film.h = Film(); kind = sys.argv[1]
h.wait_frame(71 * 9); h.home(); h.move(330, 250, .5)
if kind == 'dee': h.menu('Editable', after=1)
h.open('Load', 'selector'); h.type('C', .7); h.type('HOIR.' + kind.upper(), .2); h.shot('typed_reopen'); h.key('Return', 16)
h.key('e', 3); h.move(560, 370, .5); h.wait(1); h.shot('reopened_' + kind)
