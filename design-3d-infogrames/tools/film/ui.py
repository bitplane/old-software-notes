#!/usr/bin/env python3
import os
import subprocess
import sys
from time import sleep

import numpy as np
from PIL import ImageGrab

def xdo(*args):
    subprocess.run(['xdotool', *map(str,args)], check=True)

def detect_cursor():
    pixels = np.asarray(ImageGrab.grab(xdisplay=os.environ['DISPLAY']))
    y, x = np.where((pixels[:,:,0] >= 232) & (pixels[:,:,0] <= 242) & (pixels[:,:,1] >= 62) & (pixels[:,:,1] <= 85) & (pixels[:,:,2] >= 62) & (pixels[:,:,2] <= 85))
    if not len(x) or max(x)-min(x) > 60 or max(y)-min(y) > 60:
        raise RuntimeError(f'Could not locate guest pointer ({len(x)} matching pixels)')
    return int(min(x)), int(min(y))

def cursor():
    for _ in range(40):
        try:
            return detect_cursor()
        except RuntimeError:
            sleep(.035)
    return detect_cursor()

def move(tx,ty):
    x,y = cursor()
    for _ in range(35):
        dx,dy=tx-x,ty-y
        if abs(dx)<4 and abs(dy)<4:
            return
        mx,my=(min(80,max(-80,round(v/1.59))) for v in (dx,dy))
        xdo('mousemove_relative','--',mx,my)
        sleep(.09)
        try:
            x,y = detect_cursor()
        except RuntimeError:
            x,y = x+round(1.59*mx),y+round(1.59*my)
    raise RuntimeError(f'Cursor at {cursor()}, wanted {(tx,ty)}')

def menu(tx, ty, subx=None, suby=None):
    for _ in range(4):
        xdo('mouseup', 3)
        sleep(.16)
        move(tx, 120)
        sleep(.18)
        before = np.asarray(ImageGrab.grab(xdisplay=os.environ['DISPLAY']))[105:140,170:1000]
        xdo('mousedown', 3)
        sleep(.4)
        after = np.asarray(ImageGrab.grab(xdisplay=os.environ['DISPLAY']))[105:140,170:1000]
        if np.any(before != after, axis=2).sum() > 1000:
            break
        xdo('mouseup',3)
        move(tx,180)
        sleep(.25)
    else:
        raise RuntimeError('menu did not open')
    move(tx,ty)
    sleep(.42)
    if subx is not None:
        move(subx,ty)
        sleep(.42)
        move(subx,suby)
        sleep(.42)
    xdo('mouseup',3)
    sleep(1.3)

