"""python3 -B mes.py make | shoot  : two more measurement files, and their pictures after a restart"""
import sys
from piece import *
def save_as(path):
    click(367,497); time.sleep(1.2); type_(path); key('Return'); time.sleep(1.5)
def fill(button, values):
    click(*button); time.sleep(1.0)
    for i, v in enumerate(values):
        if i: key('Tab')
        if v is not None: type_(str(v))
    shot(f'{W}/shots/typed-{button[1]}.png')
    key('Return'); time.sleep(1.0); print(titles())
if sys.argv[1] == 'make':
    load('plain-a.mes')
    fill((611,367), [19.125, 15.625, 16.375, 18.875, 6.125, 21.875, 23.125, 14.625, 11.375, 4.875, 17.125])
    save_as('C:\\PP\\fine\\plain-a-front-plus1.mes')
    click(510,278); time.sleep(2.5); sloper('sloper-front-basic-front-plus1in', 'front', 'basic'); click(664,556); time.sleep(1.5)
    load('plain-a.mes')
    fill((611,400), [None]*11 + [7.5])
    save_as('C:\\PP\\fine\\plain-a-backarmhole.mes')
else:
    n = sys.argv[2]
    load(f'fine\\{n}.mes')
    def crop(i): shot(f'{W}/shots/{n}-{i}.png', crop='465x410+280+180')
    crop(0)
    click(611, 367 if 'front' in n else 400); time.sleep(1.2); crop(1)
    import subprocess
    subprocess.run(['montage', f'{W}/shots/{n}-0.png', f'{W}/shots/{n}-1.png', '-tile', '2x', '-geometry', '+3+3', '-background', '#404040', f'{W}/out/{n}.png'], check=True)
