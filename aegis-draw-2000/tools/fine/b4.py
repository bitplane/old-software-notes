from dl import *
D_ = {}
def d(n):
    def w(f): D_[n] = f; return f
    return w
def reset(): font(5, 10)
def sized(n, W, H, s="ABC abc 123"):
    def f():
        font(W, H); text(20, 60, s); return reset
    D_[n] = f
sized("text-height20", 5, 20)
sized("text-width10", 10, 10)
sized("text-long", 2, 5, "The quick brown fox jumps over the lazy dog, 0123456789 times.")
@d("text-color6")
def f():
    color(6); text(20, 60, "ABC abc 123"); return lambda: color(3)
@d("text-quote")
def f():
    text(20, 60, 'say "hi" \\ back')
@d("text-two")
def f():
    text(20, 80, "first line"); text(20, 60, "second line")
def alt(dead, ch):
    x("keydown", "Alt_L"); nap(.1); key(dead); x("keyup", "Alt_L"); nap(.1); key(ch)
def alts(k):
    x("keydown", "Alt_L"); nap(.15); key(k); x("keyup", "Alt_L"); nap(.15)
@d("text-accents")
def f():
    tool(TEXT); C(20, 60)
    typ("[");
    for k in "1234567890": alts(k)
    typ("]["); alts("a"); alts("s"); alts("c"); alts("o"); alts("z"); alts("x")
    typ("]["); alt("f", "e"); alt("k", "u"); alt("j", "space"); alt("h", "space")
    typ("]"); ret(1.5)
def dimu(n, unit, s="20,30,30.5,0"):
    def f():
        units(unit); draw(DIM, s)
        return lambda: units(0)
    D_[n] = f
dimu("dim-english-30.5", 0); dimu("dim-decimal-30.5", 1); dimu('dim-feet-80', 2, '20\',30\',80\'0",0'); dimu('dim-feet-80ft6in', 2, '20\',30\',80\'6",0')
@d("dim-font-height20")
def f():
    font(5, 20); draw(DIM, "20,30,80,0"); return reset
@d("text-empty")
def f():
    draw(LINE, "20,30,80,0"); text(20, 60, "")
@d("text-highbyte")
def f():
    tool(TEXT); C(20, 60); alt("k", "space"); ret(1.5)
