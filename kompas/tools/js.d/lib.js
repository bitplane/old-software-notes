// lib.js - helpers for driving KOMPAS-3D LT through its own scripting interface (COM), run with wscript
var fso=new ActiveXObject("Scripting.FileSystemObject"), LOG=fso.CreateTextFile("C:\\work\\log.txt",true,true);
function L(s){LOG.WriteLine(s);}
var W="C:\\draw\\", k, d;
function start(){ k=new ActiveXObject("KOMPASLT.Application.5"); k.Visible=true; }
function P(n){ var p=k.GetParamStruct(n); if(p.Init) try{p.Init();}catch(e){} return p; }
function set(p,o){ for(var a in o) try{ p[a]=o[a]; }catch(e){ L("  can't set "+a+" "+e.message); } return p; }
function newfrag(){ d=k.Document2D(); var p=P(35); set(p,{type:3,fileName:"",author:"",comment:""}); return d.ksCreateDocument(p); }
// sheet: format 0-5 = A0-A5, direct true = lying; layout "" = the program's own frame file
function newsheet(fmt,lying,lay,typ){ d=k.Document2D(); var p=P(35); set(p,{type:1,regime:0,fileName:"",author:"",comment:""});
  var s=p.GetLayoutParam(); s.Init(); s.layoutName=lay==null?"":lay; s.shtType=typ==null?1:typ; var f=s.GetSheetParam(); f.Init(); set(f,{format:fmt,multiply:1,direct:lying}); return d.ksCreateDocument(p); }
function save(n){ var r=d.ksSaveDocument(W+n); d.ksCloseDocument(); L(n+" saved "+r); }
function job(n,f){ try{ newfrag(); f(); save(n+".frw"); }catch(e){ L("ERR "+n+" "+e.number+" "+e.message); try{d.ksCloseDocument();}catch(x){} } }
function R(n,r){ L("  "+n+" -> "+r); return r; }
