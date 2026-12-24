# the notice and the window. LETTER is what the notice asks for this time. A mark such as a2.3 is where the third sentence of line a2 belongs
exec(open(D+'/letter.py').read()); view(.3,729,6.81); pos[:]=[420,300]; x('mousemove 420 300'); wait(.3); record('f0')
mark('a2'); wait(1.5); mark('a2.3'); wait(.2); click(50,466,after=.6); typ(LETTER); wait(1.5)
mark('a3'); dbl(380,16,after=1); wait(.3); move(450,380); wait(.3); mark('a3.2'); move(6,722); wait(1.6); move(965,75); wait(.6); shot('f0')
end('f0')
