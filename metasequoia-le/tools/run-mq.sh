# runs INSIDE tools/sandbox: the program in a 1024x768 Wine desktop. $1 = optional file to open
export WINEPREFIX=$PWD/wp WINEDEBUG=-all LIBGL_ALWAYS_SOFTWARE=1 GALLIUM_DRIVER=llvmpipe
cd wp/drive_c/mq && wine explorer /desktop=cad,1024x768 'C:\mq\Metaseq.exe' $1
wineserver -w
