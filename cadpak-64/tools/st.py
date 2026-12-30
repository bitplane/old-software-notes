from PIL import Image
im=Image.open('shots2/st.png').convert('RGB')
r,g,b=im.getpixel((20,300))                      # border colour
reg=im.crop((64,481,340,491)).resize((1,1),Image.BOX).getpixel((0,0))
if r<190 and g>200 and b>100 and b<190: print('graphic')
elif reg[2]>130 and reg[0]<130 and reg[1]<150: print('menu')
else: print('text')
