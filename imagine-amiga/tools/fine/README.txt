Scripts of the finer test set (../../../testdata/fine). In a work folder J=~/work/NAME, made with
../setup.sh, put these files in J/scripts and make J/out. boot.sh starts the emulator in the Detail editor (change the
display number and folder name in it and in drv.py). Each b*.py is one batch, run in the box with python3 -B -I;
the batches were run in number order and build on each other's files. check.py compares the files with the numbers in
table.py; reopen.py and pics2.py make the pictures.
