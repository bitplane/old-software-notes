@echo off
rem Internet Explorer runs with the Desktop as its current folder, and the program uses relative paths,
rem so give it its data folders there. Run once, with My Pattern Designer closed.
set M=C:\Progra~1\MyPatt~1\MPD
xcopy %M%\mypatterns C:\WINDOWS\Desktop\MyPatterns /E /I /Y /Q
xcopy %M%\myfabrics C:\WINDOWS\Desktop\MyFabrics /E /I /Y /Q
copy /y %M%\MPDAlias.txt C:\WINDOWS\Desktop
dir /b C:\WINDOWS\Desktop
