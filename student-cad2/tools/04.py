from lib import *
def two(): tool('line'); put(1000,1000,2000,1000); none(); tool('line'); put(1000,1500,2000,1500); none()
def grouped(n): 
    def f(): two(); all_(); macro(n); none()
    return f
def nest(): two(); all_(); macro('INNER'); none(); all_(); macro('OUTER'); none()
def hidden(): two(); all_(); macro('AB'); do('i:M,13','w:1.2'); shot('hid')
def marked(): two(); pick(1500,1500)
make('MACR00',two); make('MACR01',grouped('AB')); make('MACR11',grouped('ABCDEFGHIJK')); make('MACR02',nest)
make('MACRHD',hidden); make('MARK01',marked,keepmark=True)
# the same macro written by Macro > Sichern
start(); new('MACF00'); two(); all_(); macro('AB'); none(); all_(); msave('MACF01'); shot('MACF01')
import os; print('MACF01',os.path.getsize(W+'/work/st/d/MACF01.ZEI'))
