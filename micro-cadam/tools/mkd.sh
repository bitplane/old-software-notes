# mkd.sh: a 32 MB FAT16 second disk (D:) with the program on it; C: keeps DOS and the drivers (run in tools/box)
W=${MCW:-$HOME/work/micro-cadam}; export MTOOLS_SKIP_CHECK=1
python3 -I - <<P
import struct
n=64*16*63; f=open('$W/hd/d.img','wb'); f.truncate(n*512)
m=bytearray(512); m[446:462]=struct.pack('<B3sB3sII',0,b'\x01\x01\x00',6,b'\x0f\x3f\x3f',63,n-63); m[510:]=b'\x55\xaa'; f.write(m)
P
mformat -i $W/hd/d.img@@32256 -T $((64*16*63-63)) -h 16 -s 63 -H 63 ::
mcopy -s -o -i $W/hd/d.img@@32256 $W/un/MCADAM ::/
sed 's/C:\\MCADAM/D:\\MCADAM/g; s/^CD \\MCADAM/D:\r\nCD \\MCADAM/' $W/conf/AUTOEXEC.BAT > $W/conf/AUTOEXEC.D
sed -i 's/^PATH=.*/PATH=C:\\;C:\\WINDOWS;C:\\WINDOWS\\COMMAND;D:\\MCADAM\r/; s/^D:\\MCADAM\\MSMOUSE.COM/C:\\MCADAM\\MSMOUSE.COM/' $W/conf/AUTOEXEC.D
mcopy -o -i $W/hd/w98.img@@32256 $W/conf/AUTOEXEC.D ::/AUTOEXEC.BAT
