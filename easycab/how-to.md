# Running EasyCab Pro 5.0

The 1,035,034-byte shareware archive is `disc4/cad/easy3250.zip` from DiscMaster item 10269. Its SHA-256 is `29bfd4d292cfce80eb01940123326a5fb2503f52d495570a56ec0f6ec5233a8c`. The unpacked `Easycab.exe` is 1,444,352 bytes and has SHA-256 `cba19fd0c13c37154e7b3048ce204d99470835daaa9eb17a76585ca6ce21be37`. [DiscMaster item 10269](https://discmaster.textfiles.com/browse/10269)

The desktop product's old site showed a parked landing page when checked. There are later desktop releases in download listings. Current desktop sales could not be verified. [Former product site](https://www.easycab.com/) [Later desktop release listing](https://easycab.software.informer.com/)

## Tested runtime

- Wine 11 on a private prefix. The local shell sandbox terminates Wine's 32-bit transition. Run the Wine commands in an environment that supports WoW64 while preserving the filesystem and network restrictions.
- The prepared prefix was missing 32-bit Wine DLLs and drivers. Copying the matching Wine package's i386 Windows DLLs, executables and drivers into the private prefix's `windows/syswow64` let the application start. In particular it needs `winspool.drv`. The 64-bit Wine system files were initialized with Wineboot.
- Xvfb displays :710 through :713 were used, with no TCP listener, an Xauthority cookie and GLX disabled. The local Xvfb crashed at startup with GLX enabled. The application was started through a Landlock and seccomp wrapper with a private Wine prefix, no Z drive, no home-folder links and IP sockets blocked. Its runtime account was named `user`.
- The install manifest pairs `Source.inf` and `Target.inf` line for line. It describes the `Easycab v5.0` folder and its subfolders. The session used that layout after copying the files listed in the manifest into the private prefix. Setup itself showed negative free space on the host's large disk. The supplied `tools/small-drive.c` wrapper made Wine report a 512 MiB disk to old code. Setup then showed about 536 decimal MB and got as far as writing the uninstall display name, where it reported an error. The application ran from the staged files.
- Create an empty `C:\System` in the private prefix before the first limited-mode sign-up. EasyCab reported **Unable To Finish Installation** when that directory was missing. With the directory present, the built-in trial option completed and the application populated it itself. Use offline placeholders for the compulsory registration fields, accept limited features, and leave activation fields blank. No network request or registration form was sent. `Register.frm` and the files the application creates in `C:\System` are private runtime files.
- On first launch and on the same-day restarts the splash displayed 30 days remaining. Limited mode was selected again when the registration form reappeared. The expiration date and activated behavior were not tested.

## Capturing fixtures

The design in the cabinet preview comes from the cabinet designer. A save creates both the recipe and the front bitmap. Save with the cabinet canvas unobscured. Reopen through **Open Cabinet Library** to check both the preview and the editable cabinet. Projects are reopened through Project Manager before opening Wall Designer. **Open Raised Panel Library** loads the preset silently. Then open Raised Panel Designer to check it.

Print buttons were present. A configured printer and a separate wall bitmap export were not verified. The native cabinet bitmap is a separate observed output.

The IP socket filter generator used by the launcher is `tools/wine-filter.py`. It uses libseccomp for both native amd64 and i386 system calls. Keep the filter and a filesystem allowlist in the launcher. The compiler command for the disk-size wrapper is `cc -Wall -Wextra -fPIC -shared -o small-drive.so small-drive.c -ldl`.
