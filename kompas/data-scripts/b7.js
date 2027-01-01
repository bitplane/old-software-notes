start(); var e,q;
job("template-line",function(){});
try{ newfrag(); d.ksLineSeg(0,0,30,10,1); R("frt",d.ksSaveDocument("C:\\draw\\template-line.frt")); d.ksCloseDocument(); }catch(x){L("ERR "+x.message);}
try{ R("new",newsheet(4,false,"",1)); d.ksLineSeg(50,100,80,110,1); R("cdt",d.ksSaveDocument("C:\\draw\\template-sheet.cdt")); d.ksCloseDocument(); }catch(x){L("ERR "+x.message);}
try{ new3("Box"); extr(24,sketch(1,function(){ rect(0,0,30,20); }),12); R("m3t",D3.SaveAs("C:\\draw\\template-box.m3t")); D3.close(); }catch(x){L("ERR "+x.message);}
