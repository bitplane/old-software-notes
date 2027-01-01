start();
function ln(x1,y1,x2,y2){ return d.ksLineSeg(x1,y1,x2,y2,1); }
job("group-two",function(){ var g=d.ksNewGroup(0); ln(0,0,30,0); ln(0,10,30,10); ln(0,20,30,20); d.ksEndGroup(); R("s",d.ksSaveGroup(g,"Rails")); g=d.ksNewGroup(0); d.ksCircle(15,40,5,1); d.ksEndGroup(); R("s",d.ksSaveGroup(g,"Wheel")); });
job("text-bold",function(){ R("t",d.ksText(0,0,0,5,1,0x100,"Pipe 25")); });
