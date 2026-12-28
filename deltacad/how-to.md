# Running the 1997 shareware build

The installer is a Windows 3.1 NE program. The installed DeltaCad editor is a 32-bit PE program. Tested on Wine 11.0 with a fresh Wine prefix in Bubblewrap and a local Xvfb display.

1. Start an unused hidden Xvfb display with X authorization and TCP listening off. Use `-extension GLX` if the software GLX path crashes while starting Xvfb. Start the window manager on the same display.
2. Run Wine in its own filesystem and network sandbox. Bind its Wine installation, system libraries, the work folder and the hidden X socket. Give it a private home. Set `WINEARCH=wow64`, initialize the prefix with `wine wineboot -i`, then remove the `z:` drive. Check the Windows user directories for links outside the prefix.
3. Run `wine winecfg -v win31`. Copy the archive's SETUP.EXE into the prefix and launch it. Choose Continue and let it install to `C:\DELTACAD`. Close the shortcut folder that opens over the installer. Choose Restart Windows on the final installer screen.
4. Run `wine winecfg -v win95`. From inside the installed editor directory, run `wine DELTACAD.EXE`. An explicit DC or DXF path can also be passed as an argument. Press Enter at the registration reminder.
5. Exit with File → Exit. Run the same editor command to check saved drawings in a new process.

The installer reported a directory creation error under Wine's default Windows version. A precreated target directory also gave the error. With Wine reporting Windows 3.1, the installation copied the editor and completed. The sandbox used for this test required a Wine host that could run its 16-bit loader.

On some launches, Wine's Explorer process made a full-display X11 InputOnly window and the keyboard worked while mouse clicks missed DeltaCad. On the dedicated hidden display, unmapping that InputOnly window restored mouse input. Use `xwininfo` to confirm the window class and size before acting on it.

The 90-day shareware reminder appeared at startup. The tests ran with the current date. What happens after 90 days was outside this test.

The follow-up guide used the original `DELTACAD.HLP` topics and their diagrams and shortcut tables, extracted locally with [HelpDeco](https://github.com/pmachapman/helpdeco). The isolated editor reported a missing default printer on Print Preview.
