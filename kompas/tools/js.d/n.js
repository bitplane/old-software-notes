start();
function arr(n){ return k.GetDynamicArray(n); }
function strs(a,z){ var c=P(111); for(var i=0;i<z.length;i++){ c.str=z[i]; a.ksAddArrayItem(-1,c);} return a; }
function item(x,h,fl){ var t=P(31); t.s=x; if(h||fl){ var f=t.GetItemFont(); f.Init(); if(h) f.height=h; if(fl) for(var i=0;i<fl.length;i++) f.SetBitVectorValue(fl[i],true); t.SetItemFont(f);} return t; }
function ldim(o,dr,tx,strl){ p=P(45); s=p.GetSPar(); s.Init(); set(s,{ps:0,basePoint:1}); set(s,o); g=p.GetDPar(); g.Init(); set(g,{pl1:false,pl2:false,pt1:1,pt2:1,textPos:0,textBase:0,shelfDir:0,ang:0,lenght:0}); set(g,dr||{}); t=p.GetTPar(); t.Init(false); set(t,{style:3,sign:0,bitFlag:1}); set(t,tx||{}); if(strl) strs(t.GetTextArr(),strl); return R("dim",d.ksLinDimension(p)); }
job("dim-stacked",function(){ var o={x1:0,y1:0,x2:40,y2:0,dx:0}, L1=[[1+4,["2x"]],[1+0x80,[" deep"]],[1+0x10,["H7"]],[1+0x20,["+0,1","-0,2"]],[1+0x30,["H7"]],[1+0x200,[]],[1+0x400,[]],[1+2,[]],[1+0x40,["mm"]]];
 for(i=0;i<L1.length;i++){ o.dy=12*(i+1); ldim(o,{},{bitFlag:L1[i][0]},L1[i][1]); } });
