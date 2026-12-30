from film import *
import sys; sys.argv=["film.py"]
import film
h=film.h=Film(); h.open('Save','selector'); h.type('PART.ASC',.1); h.key('Return',1); h.shot('saved'); h.menu('Editable'); h.open('Save','selector'); h.type('PART.DEE',.1); h.key('Return',1); h.menu('Editable'); print(h.frame())
