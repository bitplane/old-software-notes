// serve.js - start GammaCAD PRO 3 once, then run each c:\work\cmd.txt that appears (JScript; a = application, v = view)
var fso = new ActiveXObject("Scripting.FileSystemObject"), a = null, v = null, out = "";
function say() { var s = [], i; for (i = 0; i < arguments.length; i++) s.push(String(arguments[i])); out += s.join(" ") + "\r\n"; }
if (WScript.Arguments.length == 0) {
  a = new ActiveXObject("GammaCAD.Application.3");
  a.Visible = true;
  a.NewDocument();
  v = a.GetView();
}
for (;;) { try {
  if (fso.FileExists("c:\\work\\cmd.txt")) {
    var f = fso.OpenTextFile("c:\\work\\cmd.txt", 1), code = f.ReadAll();
    f.Close();
    fso.DeleteFile("c:\\work\\cmd.txt");
    out = "";
    try { eval(code); } catch (e) { out += "ERROR " + e.number + " " + e.message + "\r\n"; }
    f = fso.CreateTextFile("c:\\work\\out.tmp", true);
    f.Write(out + "done");
    f.Close();
    if (fso.FileExists("c:\\work\\out.txt")) fso.DeleteFile("c:\\work\\out.txt");
    fso.MoveFile("c:\\work\\out.tmp", "c:\\work\\out.txt");
    if (code.indexOf("QUIT") == 0) break;
  }
  } catch (e) {}
  WScript.Sleep(100);
}
