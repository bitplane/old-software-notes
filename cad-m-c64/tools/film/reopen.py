"""loads the saved drawing into a CAD-M that has nothing drawn yet and takes its picture (shots/reopened.png)"""
import sys; sys.path.insert(0,'scripts'); from film import *
b=Film.start('main_nd'); b.hold_by_ping(); b.wait(.5); b.png('empty')
b.m2('disc',after=.9); b.push('left',.1,.3); b.push('left',.1,.3); b.wait(.3); b.fire(after=.6); b.type('TANK',.25); b.wait(.3); b.type('\n'); b.wait(2); b.png('loading'); b.wait(20); b.type('\n'); b.wait(3); b.png('reopened'); print(b.xyz()); b.cmd(0xbb)
