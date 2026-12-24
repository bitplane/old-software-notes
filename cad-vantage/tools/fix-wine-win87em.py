# fix-wine-win87em.py IN OUT - writes a copy of Wine's own win87em.dll16 (tried with 9.0 and 11.0) with two constants changed.
# Wine lets "denormal operand" faults through (control word & ~0xC3) but has nothing to handle them, as Windows 3.1 did, so
# CAD Vantage ends in EXCEPTION_FLT_UNDERFLOW on Edit > Select. With & ~0xC1 the processor deals with such numbers itself.
# Only Wine is changed, not CAD Vantage.
import sys,re
b=open(sys.argv[1],'rb').read()
for pat,new in ((rb'\xb9\x30\x13\0\0(?=.{0,16}?\x9b\xd9\x2d|\x66\x89\x0d)',b'\xb9\x32\x13\0\0'),(rb'\x24\x3c(?=.{4,16}?\x9b\xd9\x2d)',b'\x24\x3e')):
    assert len(re.findall(pat,b,re.S))==1,pat; b=re.sub(pat,lambda m:new,b,flags=re.S)
open(sys.argv[2],'wb').write(b); print('done')
