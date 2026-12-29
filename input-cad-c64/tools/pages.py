import sys,re,subprocess
f=sys.argv[1]
for r in sys.argv[2:]:
    t=subprocess.run(['pdftotext','-f',r,'-l',r,f,'-'],capture_output=True,text=True).stdout
    t=re.sub(r'[\u00ad]\s*\n','',t); t=re.sub(r'(?<=[a-zäöüß])-\n(?=[a-zäöüß])','',t)
    t=re.sub(r'\n{2,}','\n',t); t=re.sub(r'(?<![.:!?])\n(?=[a-zäöüß(])',' ',t)
    print('#####',f,'page',r); print(t)
