#!/bin/bash
# build.sh - make opengl32.dll from glfix.c with the unpacked cross compiler
cd "$(dirname "$0")"; T=$HOME/tmp/floorplan-3d-learn/mingw/root/usr; P=$T/bin/i686-w64-mingw32; export PATH=$T/bin:$PATH
W=/opt/wine-stable/lib/wine/i386-windows/opengl32.dll
$P-objdump -p $W | awk '/\[Ordinal\/Name Pointer\]/{p=1;next} p&&/\[ *[0-9]+\]/{print $NF} p&&/^$/{exit}' | grep -E '^(gl|wgl)' | sort -u > names.txt; wc -l names.txt
awk '{printf "#define I_%s %d\n",$1,NR-1}' names.txt > idx.h
{ echo 'const char *names[] = {'; sed 's/.*/"&",/' names.txt; echo "}; void *real[$(wc -l < names.txt)]; const int nnames = $(wc -l < names.txt);"; } > table.c
own=" wglDeleteContext glPolygonMode wglMakeCurrent glFlush glFinish glNewList glEndList glRenderMode "
draw=" glBegin glCallList glCallLists glDrawArrays glDrawElements glClear glDrawPixels glBitmap glRectf glRecti glRectd glRects glInterleavedArrays glArrayElement glCopyPixels "
{ echo '.text'; i=0; while read n; do o=$((4*i)); i=$((i+1)); echo ".globl _s_$n"; echo "_s_$n:"
  [ "$DEBUG" ] && echo " pushal; leal 36(%esp),%eax; push %eax; push \$$((i-1)); call _logcall; addl \$8,%esp; popal"
  case "$draw" in *" $n "*) echo " pushal; call _drawing; popal";; esac; echo " jmp *(_real+$o)"; done < names.txt; } > stubs.S
$P-gcc-win32 -O2 -c glfix.c table.c stubs.S || exit 1
{ echo 'LIBRARY opengl32.dll'; echo EXPORTS; while read n; do case "$own" in *" $n "*) t=$($P-nm glfix.o | grep -o "_my_$n@[0-9]*"); echo " $n = ${t#_}";; *) echo " $n = s_$n";; esac; done < names.txt; } > exp.def
$P-gcc-win32 -shared -o opengl32.dll glfix.o table.o stubs.o exp.def -lgdi32 -luser32 -static-libgcc && $P-strip opengl32.dll && ls -la opengl32.dll
