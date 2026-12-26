# Local Workbench setup

The workshop already has FS-UAE 3.2.35 and a Workbench 3.1 tree under
`shared/amiga`. The [launcher](../tools/start-workbench) copies the Workbench
components and extracted Home Builders CAD files into a private
directory, assigns `CadEaseLib:` there, starts ARexx and loads the CAD
program. Its second argument is a free X display number allocated to you.
It makes its own authenticated Xvfb display and prints the display and
authority values for local screenshots or input.

From the repository root, with a job-owned display number:

```sh
programs/home-builders-cad/new/tools/start-workbench \
    "$HOME/tmp/oc-try-home-builders-cad/hbc-workbench" 684
```

Use the launcher in the foreground. To shut it down, quit FS-UAE or
interrupt the launcher in its terminal. That stops its own emulator and
X server. It uses the local display and keeps its config and caches under
the work directory.

| Host under the work directory | Amiga |
| --- | --- |
| `system/` | `SYS:` |
| `system/HBC/` | `CadEaseLib:` |
| `projects/` | `Test:` |

For a fixture, copy its four native files to `projects/`. Open
`Test:` and the project basename. Subdirectories work, such as
`Test:plans/`. FS-UAE writes separate `.uaem` metadata files beside
some guest creations. Transfer the four native files themselves when
preparing data.

Left Amiga+N brought Workbench to the front. Left Amiga+M cycled screens.
The screen depth gadget at the upper right can also move the front screen
back. To run a companion utility from Workbench, activate the Workbench
window, then use Workbench > Execute Command. Shell commands can also
be put into a short file and run with `Execute Test:filename`.

The guest copy of the 2.0 disk makes `CadEaseLib:` writable for the
cost editor, while keeping saves on a separate `Test:` volume. A test
on that setup opened the earlier 122-record `house1` and 36-record
`garage` layouts. Both Disk 2 files were used only for compatibility.
See the [guide](../guide.md) for the empty sidecars needed by the old
`garage` layout.
