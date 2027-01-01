start();
function ln(x1,y1,x2,y2,s){ return d.ksLineSeg(x1,y1,x2,y2,s||1); }
// layers: line 0,0-30,10 on layer 0, line 0,10-30,20 on layer 1
function lay(name,col,st){ ln(0,0,30,10); d.ksLayer(1); ln(0,10,30,20); d.ksLayer(0); var p=P(9); var r=d.ksGetLayerReference(1); d.ksGetObjParam(r,p,-1); set(p,{name:name,color:col,state:st}); R("set",d.ksSetObjParam(r,p,-1)); }
job("layer-base",function(){ lay("Walls",0x0000FF,0); });
job("layer-renamed",function(){ lay("Doors",0x0000FF,0); });
job("layer-colour",function(){ lay("Walls",0x00A000,0); });
job("layer-locked",function(){ lay("Walls",0x0000FF,1); });
job("layer-hidden",function(){ lay("Walls",0x0000FF,2); });
function tx(o){ o=o||{}; R("text",d.ksText(o.x||0,0,o.a||0,o.h||5,o.k||1,o.f||0,o.s==null?"Pipe 25":o.s)); }
job("text-base",function(){ tx(); });
job("text-high",function(){ tx({h:10}); });
job("text-45",function(){ tx({a:45}); });
job("text-wide",function(){ tx({k:1.5}); });
job("text-italic",function(){ tx({f:0x40}); });
job("text-italic-off",function(){ tx({f:0x80}); });
job("text-underline",function(){ tx({f:0x400}); });
job("text-russian",function(){ tx({s:"Труба "+String.fromCharCode(216)+"25 — ёж, Щит №3"}); });
job("text-latin1",function(){ tx({s:"Caf"+String.fromCharCode(233)+" "+String.fromCharCode(252,223)+" 45"+String.fromCharCode(176)+" "+String.fromCharCode(177)+"0,1"}); });
job("text-long",function(){ var s=""; for(var i=0;i<20;i++) s+="part "+(i+101)+"; "; tx({s:s}); });
job("text-empty",function(){ tx({s:""}); });
function para(o,items){ var p=P(27); set(p,{style:1,x:0,y:0,ang:0,width:0,height:0,vFormat:0,hFormat:0}); set(p,o); R("p",d.ksParagraph(p)); for(var i=0;i<items.length;i++) R("l",d.ksTextLine(items[i])); R("e",d.ksEndObj()); }
function it(s,o){ var t=P(31); t.s=s; if(o){ var f=t.GetItemFont(); f.Init(); set(f,o); if(o.nl) f.SetBitVectorValue(0x1000,true); t.SetItemFont(f); } return t; }
job("text-arial",function(){ para({},[it("Pipe 25",{height:5,fontName:"Arial"})]); });
job("text-red",function(){ para({},[it("Pipe 25",{height:5,color:0x0000FF})]); });
job("text-three-lines",function(){ para({},[it("First",{height:5}),it("Second",{height:5,nl:true}),it("Third",{height:5,nl:true})]); });
