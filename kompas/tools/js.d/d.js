start(); var i,p,s,t;
function sheet(n,a,f){ try{ R("new",newsheet(a[0],a[1],a[2],a[3])); f(); save(n+".cdw"); }catch(e){ L("ERR "+n+" "+e.number+" "+e.message); try{d.ksCloseDocument();}catch(x){} } }
function view(n,x,y,sc,ang,name,col,st){ p=P(8); set(p,{x:x,y:y,scale_:sc,angle:ang,name:name,color:col==null?0:col,state:st==null?0:st}); var num=n; return R("view",d.ksCreateSheetView(p,num)); }
sheet("sheet-a4",[4,false,"",1],function(){});
sheet("sheet-a3",[3,true,"",1],function(){});
sheet("sheet-a4-type0",[4,false,"",0],function(){});
sheet("sheet-a4-type14",[4,false,"",14],function(){});
sheet("sheet-line",[4,false,"",1],function(){ d.ksLineSeg(50,100,80,110,1); });
sheet("sheet-views",[4,false,"",1],function(){ view(1,40,200,1,0,"Front"); d.ksLineSeg(0,0,40,10,1); d.ksCircle(20,20,10,1); view(2,120,200,0.5,30,"Half turned"); d.ksLineSeg(0,0,40,10,1); d.ksCircle(20,20,10,1); view(3,60,100,5,0,"Detail"); d.ksLineSeg(0,0,8,2,1); });
