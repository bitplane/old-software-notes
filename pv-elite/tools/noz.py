import sys; from PIL import Image
im=Image.open('c/PVDEMO/'+sys.argv[1]+'.PCX').convert('L'); x0,y0,x1,y1=map(int,sys.argv[2:6]); p=im.load()
for y in range(y0,y1): print(y,''.join('#' if p[x,y]<128 else '.' for x in range(x0,x1)))
