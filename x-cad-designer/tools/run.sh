#!/bin/bash
# run.sh DISPLAY : start.sh with the disk's volume name (from the workshop folder, in the box)
W=$(cd "$(dirname "$0")" && pwd)
sed 's/--hard_drive_0_label=SYS /--hard_drive_0_label=XCadDesigner /' "$W/start.sh" >"$W/start-x.sh"
bash "$W/start-x.sh" "$1"
