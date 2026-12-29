# Running the check

Both original ZIP archives were verified against the workshop checksums
and unpacked into separate private folders. The 3.0 executable started
directly beside its tips and help. The 2.0 executable started directly
with its accompanying files. The installer was left untested.

The session used Xvfb with TCP listening off and Openbox, first on
display :720 for prefix setup, then :721 for the actual tests. Xvfb
needed GLX disabled on this host. The Wine prefix was dedicated to the
job and had no Z drive or host-home profile links. The launch process
used Landlock for filesystem restrictions and seccomp to block Internet
sockets. An independent test confirmed that IPv4, IPv6 and listing the
host home directory were denied. Wine's 32-bit setup required a tool
launch outside the default syscall filter, with the dedicated
restrictions still active.

The application started on a blank sheet. Opening a file made another
internal window. Double-clicking the drawing's internal title bar
maximised that drawing. Use Last Step to show the entire drawing
after File → Open. Toggle through the saved steps with the adjacent
history controls. On the measured-line tool, the numeric dialog
appears at mouse release.

The 3.0 About box and the freeware About box gave the two version
numbers. The archive timestamps for 3.0 disagree with its 2000 help
and copyright text. The recorded year follows the package text.

In the box (29 December 2026): start Xvfb with `-extension MIT-SHM` (Wine crashed without it) and set the Wine registry value
`HKCU\Software\Wine\X11 Driver`, `GrabPointer=N` (drags drew nothing before).
