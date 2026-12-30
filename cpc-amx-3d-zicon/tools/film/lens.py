import wave,glob,json,os
json.dump({os.path.basename(p)[:-4]:round(wave.open(p).getnframes()/wave.open(p).getframerate(),2) for p in glob.glob('vo/*.wav')},open('lens.json','w'))
print(open('lens.json').read())
