start(); newsheet(4,false,"",1);
rect2(60,150,80,40); d.ksCircle(100,170,10,1);
function rect2(x,y,w,h){ d.ksLineSeg(x,y,x+w,y,1); d.ksLineSeg(x+w,y,x+w,y+h,1); d.ksLineSeg(x+w,y+h,x,y+h,1); d.ksLineSeg(x,y+h,x,y,1); }
save("marks-base.cdw");
