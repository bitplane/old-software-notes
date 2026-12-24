// serve.js - attach to DesignCAD (or start it), then run each c:\work\cmd.txt that appears (JScript; a = application, d = active document)
var fso = new ActiveXObject("Scripting.FileSystemObject"), a = null, d = null, out = "";
function say() { var s = [], i; for (i = 0; i < arguments.length; i++) s.push(String(arguments[i])); out += s.join(" ") + "\r\n"; }
for (;;) { try {
  if (fso.FileExists("c:\\work\\cmd.txt")) {
    var f = fso.OpenTextFile("c:\\work\\cmd.txt", 1), code = f.ReadAll();
    f.Close(); fso.DeleteFile("c:\\work\\cmd.txt"); out = "";
    try { if (!a) a = new ActiveXObject("DesignCAD.Application"); d = a.ActiveDocument; } catch (e) { out += "NOAPP " + e.number + " " + e.message + "\r\n"; }
    try { eval(code); } catch (e) { out += "ERROR " + e.number + " " + e.message + "\r\n"; }
    f = fso.CreateTextFile("c:\\work\\out.tmp", true); f.Write(out + "done"); f.Close();
    if (fso.FileExists("c:\\work\\out.txt")) fso.DeleteFile("c:\\work\\out.txt");
    fso.MoveFile("c:\\work\\out.tmp", "c:\\work\\out.txt");
    if (code.indexOf("QUIT") == 0) break;
  } } catch (e) {}
  WScript.Sleep(100);
}
