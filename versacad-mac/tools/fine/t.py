from vc import *
def um(c): opt("u",.3); key(c,.3)
T=(40,130)
@doc
def text_base(): putext("Lochplatte",T)
@doc
def text_height10(): putext("Lochplatte",T,5,10)
@doc
def text_width10(): putext("Lochplatte",T,10,5)
@doc
def text_font2(): putext("Lochplatte",T,font=2)
@doc
def text_font5(): putext("Lochplatte",T,font=5)
@doc
def text_accents():
    def k():
        for c in "aouAOU":
            opt("u",.3); key("shift+"+c.lower() if c.isupper() else c,.3)
        opt("s",.3); opt("m",.3); opt("shift+8",.3); opt("shift+o",.3)
    putext("",T,keys=k)
@doc
def text_40chars(): putext("1234567890123456789012345678901234567890",(20,130),3,5)
@doc
def text_24chars(): putext("123456789012345678901234",(20,130),3,5)
@doc
def text_signs(): putext("a+b=c; 1/2 50% #7 x-y",(20,130),3,5)
@doc
def text_unreadable(): putext("Lochplatte",T,opts=[(170,203)]); 
@doc
def text_paragraph(): putext("Zeile eins",T,opts=[(170,203),(322,79)])
if __name__=="__main__": run()
