# sums for the hive box, in millimeters
bar,gap,W=27,8,234; lo,hi=6,9; H=232
print('frame 1 1/16 x 9 1/8 inch = %.1f x %.1f'%(17/16*25.4,9.125*25.4)); print('bee space 1/4 to 3/8 inch = %.2f to %.2f'%(6.35,9.525))
for n in range(5,9):
    left=W-n*bar; g=left/(n+1); print(n,'frames: wood',n*bar,'left',left,'for',n+1,'gaps: %.2f'%g,'narrow' if g<lo else 'wide' if g>hi else 'RIGHT', '(also by 6.35 to 9.53: %s)'%('narrow' if g<6.35 else 'wide' if g>9.525 else 'RIGHT'))
print('6 frames and 7 gaps of 8:',6*bar+7*gap,'over:',W-6*bar-7*gap); print('height:',gap+H+gap,'over the frame, the frame, under it'); print('frame and block together:',bar+gap)
