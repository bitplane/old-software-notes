# boot, open drive B, start geoPaint, create document NAME
warp(); time.sleep(22); warp(); time.sleep(4)
click(605,235,w=8); click(400,375,w=1); dclick(262,210,w=2); warp(); time.sleep(12); warp(); time.sleep(4)
click(254,221,w=6); typ(os.environ.get('DOC','doc')); time.sleep(1); key('Return'); warp(); time.sleep(8); warp(); time.sleep(3); shot('new')
