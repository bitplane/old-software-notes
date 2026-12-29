@echo off
rem Run inside Windows 98 from the read-only transfer disk (D:). D:\MPD holds the unpacked 1.05 files.
xcopy D:\MPD "C:\Program Files\My Pattern Designer\MPD" /E /I /Y /Q
rem regsvr32 on MyPatLib.dll failed (0x80040154) here, so the classes are imported directly:
regedit /s D:\MPD.REG
regedit /s D:\SETUP.REG
copy /y D:\MPD.BAT C:\MPD.BAT
call D:\DATA.BAT
echo DONE
pause
