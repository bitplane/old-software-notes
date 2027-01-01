begin()
sh('highchr'); menu('Input',0); time.sleep(.8); at(339,118); time.sleep(.4); typ('HIGH ')
for k_ in ['semicolon','space','apostrophe','space','bracketleft','space','minus','space','Shift_L+semicolon','space','Shift_L+3']: key(k_); time.sleep(.15)
time.sleep(.5); shot('pg-highchr'); menu('Input',3); time.sleep(.6); done('highchr')
