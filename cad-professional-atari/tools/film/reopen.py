"""reopen.py  in a freshly started program: sets the sheet, opens C:\\FERRY.CAD, takes the picture run/shots/reopened.png"""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from perform import *
start('reopen')
c00a(); c01d(); c02a(); c02b(); c02c()
settle(3,2); move(100,100); click(189,117); settle(2,1.5); shot("listed"); click(414,323); wait(.4); key('Escape'); typ('FERRY'); settle(.8)
click(290,296); settle(1.5); wait(1.5); click(88,358); settle(2)
c03c(); right(27); settle(3,1.5); move(330,230); wait(1); shot('reopened'); stop('reopen')
