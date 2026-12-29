# makes the step files of the film; usage: steps.py snap|film
import json,sys
D='~/work/dyoh-land/film/'; T=json.load(open(D+'len.json')); film=sys.argv[1]=='film'
A={}
A['03']='w 2.6\nm 372 200 1.6\nw 0.3\nm 63 300 1\nw .1\noa n\nw 1.6'
A['04']='t 36\nw .5\nk Tab\nk Tab\nw .3\nt 24\nw .6\nk Tab\nk Tab\nw .2\nt 12\nw 1\nc 248 360\nw 1'
A['05']='w 1.4\nc 113 474\nw .3\nc 113 474\nw .8\nc 651 126\nw .3\nc 651 126\nw .6'
A['06']='w 1.4\nk o  O\nw 1.5'
A['07']='w 1.6\nd 365 278 300 306 2.6\nw .6'
A['08']='w .8\nm 80 336 1.2\nw 2.8\nd 63 336 63 351 1.4\nw 1.2'
A['09']='p 195 51\nw .3\nr 230 379 1.3\nw 2.5'
A['10']='c 509 251\nw 1.2\nm 63 460 1.4\nw .6\nc 63 474\nw 4'
A['11']='m 340 380 1.4\nw 1'
A['12']='c 300 427\nw .8\nd 63 351 63 316 1.6\nw 2.2\nc 63 182\nw 1.8'
A['13']='w 2.2\nm 372 400 1.6\nw 2\nm 480 330 1.5'
A['14']='c 63 457\nw 2.4\nc 349 301\nw 3'
A['15']='c 300 306\nw .5\nd 63 351 63 316 1.5\nw 1.5'
A['16']='p 195 51\nw .3\nr 230 379 1.3\nw 5\nc 509 251\nw 1'
A['17']='oa r\nw 1.6\nm 362 135 1.3\nw .7\nm 243 135 1.4\nw 1'
A['18']='d 332 333 243 333 2.2\nw .8\noa r\nw 1.5'
A['19']='w 1.2\np 470 51\nw .6\nr 470 106 .8\nw 5\nm 120 160 .8\nw .7\nm 236 160 .6\nw .7\nm 352 160 .6\nw .6'
A['20']='m 468 160 .6\nw .6\nc 468 160\nw 2.6\nd 365 278 575 262 2\nw .8'
A['21']='k p  P\nw 1\nd 365 278 419 370 1.5\nw .5'
A['22']='k z  Z\nw .8\nd 365 278 376 372 1.3\nw .4\nk z  Z\nw .8\nd 365 278 462 372 1.3\nw .6'
A['23']='c 63 474\nw 5\nk w  W\nw 2\nd 366 280 365 437 1.8\nw .6'
A['24']='k w  W\nw .8\nd 365 278 473 437 1.6\nw .5\nk d  D\nw .8\nd 365 278 419 442 1.5\nw .8'
A['25']='w 1.6\np 195 51\nw .3\nr 230 211 1\nw 1.6\nd 63 354 63 351 .8\nw 3.5'
A['26']='m 80 352 .6\nw 1'
def g(a,b): return f'd 63 {a} 63 {b} .7\nw 3.3'
A['27']=g(351,346); A['28']=g(346,339); A['29']=g(339,331)
A['30']='d 63 331 63 316 1\nw 3.6\np 195 51\nw .3\nr 230 238 1\nw 4'
A['31']='p 605 51\nw .5\nr 605 106 .9\nw 2\nc 195 301\nw 3.5\nt SHADEOAK\nw .6\nk Return\nw 13'
A['32']='c 394 432\nw .6\nc 64 351\nw .5\nc 400 160\nw .6\nt OAK 24 FT OUT\nw .6\nc 64 104\nw 1.5'
A['33']='w 1\np 120 51\nw .4\nr 147 189 .9\nw 3.5\nk Return\nw 9'
A['34']='p 605 51\nw .5\nr 605 79 .5\nw 6\nm 400 440 1.5\nw 2'
order=sorted(A); GAP=.45
def part(name,ls,pre=''):
    o=[]
    if film: o.append('rec '+D.replace('/home/user','/home/user').replace('/work/','/tmp/')+name+'.avi')
    o.append(pre)
    for l in ls:
        o+=['mark '+l,A[l],'until %.2f'%(T[l]+GAP)]
        o.append('s L'+l)
    if not 0: o.append('s E'+ls[-1])
    if film: o+=['w 1','stop']
    open(D+name+'.steps','w').write('\n'.join(x for x in o if x)+'\n')
part('p1',[x for x in order if x<'15']); part('p2',[x for x in order if '15'<=x<'23']); part('p3',[x for x in order if '23'<=x<'31']); part('p4',[x for x in order if x>='31'])
