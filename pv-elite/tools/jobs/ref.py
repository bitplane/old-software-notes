import sys
def ref(n):
    menu('File',1); filename(n); k('Return'); time.sleep(.6)
    if px(300,140)==TEAL: c(374,241); time.sleep(.6)
    opened(n); at(380,430); time.sleep(.2); shot('ref-'+n)
    menu('Output',3); time.sleep(.3); c(237,239); time.sleep(1.2)
    for _ in range(20):
        if px(150,192)==TEAL and px(400,300)!=TEAL: break
        time.sleep(.2)
    k('Return'); time.sleep(.4); home()
click(); home()
