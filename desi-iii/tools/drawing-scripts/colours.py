new('Colours')
for i in range(1,11):
    s.pen(i); s.at(f'20\\{20*i}',f'120\\{20*i}')
shot('colours'); print('colours done')
s.pen(3); new('Patterns')
for i in range(1,17):
    s.pen(None,i); s.at(f'20\\{20*i}',f'220\\{20*i}'); show(i)
shot('patterns'); s.pen(3,1)
