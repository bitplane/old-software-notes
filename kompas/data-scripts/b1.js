start();
function ln(x1,y1,x2,y2,s){ return d.ksLineSeg(x1,y1,x2,y2,s||1); }
function base(){ return ln(0,0,30,10); }
job("empty",function(){});
job("line-negative",function(){ ln(-12.5,-7.25,40,20); });
job("line-third",function(){ ln(1/3,2/3,100/3,200/7); });
job("line-huge",function(){ ln(0,0,1000000,500000); });
job("line-tiny",function(){ ln(0,0,0.01,0.005); });
job("line-deleted",function(){ base(); var b=ln(5,20,25,40); R("del",d.ksDeleteObj(b)); });
job("line-moved",function(){ var a=base(); R("move",d.ksMoveObj(a,10,5)); });
job("line-turned",function(){ var a=base(); R("rot",d.ksRotateObj(a,0,0,90)); });
job("line-mirrored",function(){ var a=base(); R("sym",d.ksSymmetryObj(a,0,0,0,10,"0")); });
job("line-copied",function(){ var a=base(); R("copy",d.ksCopyObj(a,0,0,0,10,1,0)); });
job("arc-zero",function(){ R("arc",d.ksArcByAngle(12,7,5,300,60,1,1)); });
job("circle-thin",function(){ d.ksCircle(12,7,5,2); });
function fill(c,x){ d.ksColouring(c); d.ksCircle(x,20,15,1); R("e",d.ksEndObj()); }
job("fill-red",function(){ fill(0x0000FF,20); });
job("fill-blue",function(){ fill(0xFF0000,20); });
job("fill-red-under",function(){ fill(0x0000FF,20); fill(0xFF0000,32); });
job("fill-blue-under",function(){ fill(0xFF0000,32); fill(0x0000FF,20); });
job("fill-hole",function(){ d.ksColouring(0x0000FF); d.ksCircle(20,20,15,1); d.ksCircle(20,20,6,1); R("e",d.ksEndObj()); });
function hat(a,step){ d.ksHatch(0,a,step,0,0,0); ln(0,0,30,0); ln(30,0,30,30); ln(30,30,0,30); ln(0,30,0,0); R("e",d.ksEndObj()); }
job("hatch-45-3",function(){ hat(45,3); });
job("hatch-75-3",function(){ hat(75,3); });
job("hatch-45-6",function(){ hat(45,6); });
