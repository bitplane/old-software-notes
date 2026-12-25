"""mk.py PLANS OUTDIR NAME... - make NAME.bas from the part "== NAME" of a plans file"""
import sys, re
src = open(sys.argv[1]).read(); parts = {}
for p in re.split(r'(?m)^== ', src)[1:]:
    h, _, b = p.partition('\n'); parts[h.split()[0]] = b
HEAD = '''Dim pi As Double
Dim g As Long
Dim h As Long
Dim r As Long
Dim v As Long
Dim i As Long
Dim lay As Long
Dim lg As String
Sub Main()
 lg = ""
 pi = 4 * Atn(1)
 r = TCWDrawingClose(0)
 v = TCWDrawingNew()
'''
TAIL = '''%s v = TCWOpenOutput("C:\\TCWORK\\done.txt")
 lg = "saved " & r & lg & " end"
 r = TCWWriteOutput(v, lg)
 r = TCWCloseOutput(v)
End Sub
Sub PutP(ByVal o As Long, ByVal n As String, ByVal x As Variant)
 r = TCWGraphicPropertySet(o, n, x)
 If r <> 0 Then lg = lg & " " & n & ":" & r
End Sub
Sub PutD(ByVal o As Long, ByVal n As String, ByVal x As Double)
 r = TCWGraphicPropertySetDbl(o, n, x)
 If r <> 0 Then lg = lg & " " & n & ":" & r
End Sub
Sub Pt(ByVal x As Double, ByVal y As Double)
 r = TCWGraphicXYZAdd(g, x, y, 0)
End Sub
'''
for n in sys.argv[3:]:
    b = parts[n]; keep = b.startswith('KEEP'); b = b[4:].lstrip('\n') if keep else b
    s = (HEAD.replace(' r = TCWDrawingClose(0)\n v = TCWDrawingNew()\n', '') if keep else HEAD).replace('%s', '') + ''.join(' ' + l + '\n' for l in b.strip('\n').split('\n')) + TAIL.replace('%s', '' if 'NOSAVE' in b else ' r = TCWDrawingSaveAs("C:\\TCWORK\\%s.tcw", 0)\n' % n)
    open('%s/%s.bas' % (sys.argv[2], n), 'w', encoding='cp1252', newline='').write(s.replace(' NOSAVE\n', '').replace('\n', '\r\n'))
