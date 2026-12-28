# Running the 1994 demo and retail 1.1

The checks used the demo **3DARCH.zip**, the retail two-disk **3D Home Architect 1.1 (1994) (3.5-1.44mb).7z**, Windows for Workgroups 3.11, and DOSBox-X 2026.01.02. The retail About box dates the executable October 5, 1993. Chris Bohn is credited in retail **SETUPB.INF**, and C. Bohn in demo **3DHADEMO.INF**.

## Windows guest

DOSBox-X can use a host directory as guest C:. To install Windows for Workgroups 3.11, extract its installation disks into one guest directory and run its DOS **SETUP /I** there. Choose the standard VGA and Microsoft/IBM PS/2 mouse drivers and no network. The guest used the built-in DOS environment and these settings.

    [sdl]
    output=surface
    autolock=true
    mouse_emulation=always

    [dosbox]
    machine=svga_s3
    memsize=32

    [cpu]
    core=normal
    cputype=486
    cycles=fixed 45000

    [mixer]
    nosound=true

    [autoexec]
    mount c guest
    c:
    path c:\windows
    win

The stock Windows VGA driver gives 640×480 with 16 colors. With Xvfb on the test host, **-extension GLX** avoided a host graphics-driver crash. Capture the mouse with **Ctrl+F10**. The editor was checked with the stock PS/2 driver, **SDL_VIDEO_X11_XINPUT2=0** and **SDL_MOUSE_RELATIVE_MODE_WARP=1** for X11 automation. The demo also played with the VBMouse Win16 driver and **mouse_emulation=integration**.

Use separate guest copies if you wish to keep both installers' Program Manager groups. Both use **3DHOME.GRP**. [DOSBox-X Windows 3.1x setup guide](https://github.com/joncampbell123/dosbox-x/wiki/Guide%3AInstalling-Windows-3.1x), [VBMouse](https://git.javispedro.com/cgit/vbados.git/)

## Demo

Keep **SETUP.EXE**, **DISK.ID**, **3DHADEMO.INF**, **NEW.001** and **README.WRI** together. The default installation directory **C:\3DHADEMO** contains **3DHADEMO.EXE** (2,799,074 bytes) and **README.WRI** (2,816 bytes). The NE executable identifies itself as a Macromedia Director Windows Projector. Its opening card, feature slides, animated plan, library browsing and 3D kitchen played in Windows, and the presentation returned to introductory material during extended playback. No plan files or WinHelp are installed by Setup. The drawings displayed on the stage are part of the presentation.

Wine 11.0 could show its virtual desktop on the hidden server but failed to start the Win16 setup with a ShellExecute file error. The unmodified setup installed and ran inside Windows for Workgroups under DOSBox-X.

## Retail disks

Extract both FAT12 images with a tool such as 7-Zip. Put Disk 1's **SETUP.EXE**, **SETUPB.INF**, **DISK.ID** and **NEW.001** in a directory such as **C:\HOMESET**, and add **NEW.002** from Disk 2. Run **C:\HOMESET\SETUP.EXE** in Windows and accept **C:\3DHOME**. It consumed both data files without a second disk prompt in this layout. Keep the libraries, **ERROR.INT**, **3DHOME.HLP** and **TBPRO*.DLL** alongside **3DHOME.EXE**. Retail Help was opened in Windows and its topics were also inspected with HelpDeco. [HelpDeco port](https://github.com/rofl0r/helpdeco)

To reproduce the print test, install the Windows **Apple LaserWriter** driver on **LPT1** in Control Panel. Set **parallel1=file file:print.ps timeout:1000** in DOSBox-X's **[parallel]** section. Select the plan, choose **File → Print**, then select **Entire Plan/View** and **Full Page**. The spool data includes Ctrl+D at each end. Strip those two bytes in a temporary viewing copy if the interpreter expects the first bytes to be **%!**.

The supplied tutorial floor opened in the editor. The native test plans were reopened after restarting the editor. The tests used demo playback and retail editing in separate guests.
