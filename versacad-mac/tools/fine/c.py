from vc import *
P=((40,100),(140,100),(90,85),(75,87))
@doc
def dim_linear():
    dimtext(LIN,(338,313),(170,313)); dimdraw(LIN,*P)
@doc
def dim_linear_vertical(): dimdraw(LIN,(40,100),(40,160),(25,130),(10,125))
@doc
def dim_linear_slant(): dimdraw(LIN,A,B,(100,110),(95,110))
@doc
def dim_linear_precision1(): dimset(LIN,pops=[(390,223,-4)]); dimdraw(LIN,*P); dimset(LIN,pops=[(390,223,4)])
@doc
def dim_linear_mark3(): dimset(LIN,(417,284)); dimdraw(LIN,*P); dimset(LIN,(393,284))
@doc
def dim_linear_line1(): dimset(LIN,(368,252)); dimdraw(LIN,*P); dimset(LIN,(441,252))
@doc
def dim_linear_broken(): dimset(LIN,(148,264)); dimdraw(LIN,*P); dimset(LIN,(148,248))
@doc
def dim_linear_outside(): dimset(LIN,(148,280)); dimdraw(LIN,*P); dimset(LIN,(148,248))
@doc
def dim_linear_inch(): dimset(LIN,pops=[(390,200,1)]); dimdraw(LIN,*P); dimset(LIN,pops=[(390,200,-1)])
@doc
def dim_linear_tolerance():
    dimset(LIN,pops=[(253,144,1)]); dimdraw(LIN,*P); dimset(LIN,pops=[(253,144,-1)])
if __name__=="__main__":
    if "OPEN" in sys.argv: sys.argv.remove("OPEN")
    run()
