start();
var f=new Enumerator(fso.GetFolder("C:\\draw").Files), names=[]; for(;!f.atEnd();f.moveNext()) names.push(f.item().Name);
if(!fso.FolderExists("C:\\again")) fso.CreateFolder("C:\\again");
for(var i=0;i<names.length;i++){ var n=names[i], e=n.substr(n.length-3), r=[];
 try{
 if(e=="cdw"||e=="frw"){ d=k.Document2D(); r.push(d.ksOpenDocument(W+n,true)); r.push(d.ksSaveDocument("C:\\again\\"+n)); d.ksCloseDocument(); }
 else if(e=="m3d"){ D3=k.Document3D(); r.push(D3.Open(W+n,true)); r.push(D3.SaveAs("C:\\again\\"+n)); D3.close(); }
 else continue;
 }catch(x){ r.push("ERR "+x.message); }
 L(n+" "+r.join(" "));
}
k.Quit();
