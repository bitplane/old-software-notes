"""title.py - from the just started Workbench: opens the disk and the program, and records the title picture as rec/title.mkv, and the click that ends it"""
from rec import *
import rec
rec.TRIAL=False; awake(1); h=Rec(speed=1.5)
try:
    h.home(); h.dclick(596,275); time.sleep(5); h.dclick(56,105); time.sleep(3); h.goto(639,399); time.sleep(9); h.shoot('title'); h.start('title'); h.m('title'); time.sleep(4); h.stop('title')
finally: h.close(); awake(0)
