import sys; from rec import *
r=Rec(); r.key('ctrl+o', least=3); r.type('C:\\Drawings\\DEERCAMP.dbp'); r.key('Return', least=8, most=20); grab().save(f'{W}/shots/reopened.png')
