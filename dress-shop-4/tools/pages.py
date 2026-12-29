import re, os, sys, glob, html
os.chdir(sys.argv[1])
for f in sorted(glob.glob('*.htm'), key=str.lower):
    t = open(f, encoding='cp1252', errors='replace').read()
    title = (re.search(r'<title>(.*?)</title>', t, re.I|re.S) or [None,''])[1].strip()
    hrefs = sorted(set(re.findall(r'''["']([A-Za-z0-9_/]+\.htm)\b''', t)))
    applet = 'APPLET' if 'Patterns.class' in t else ''
    alerts = len(re.findall(r'\balert\(', t)); 
    sel = len(re.findall(r'<select', t, re.I)); inp = len(re.findall(r'<input', t, re.I)); areas=len(re.findall(r'<area', t, re.I))
    print(f"{f} [{len(t)}] sel={sel} inp={inp} area={areas} alert={alerts} {applet} :: {title[:40]} -> {' '.join(hrefs)}")
