# Running tmtp (command line, no window)

Python 2 code. The box has no python2 and apt has none, so: PyPy 2.7 v7.3.20 (portable tarball from
downloads.python.org, sha256 aa3bb92dbb529fa2d4920895b16d67a810b0c709207857d56cfe4a6e3b41e02a) and
pysvg 0.2.1 (PyPI, sha256 f447d39d47674176d277a21616597812c662d62834e136360e86d3f914270f36), both unpacked
into the work folder. Nothing added to the box's image. No change to the program's code, no Python 3 patch.

    W=$HOME/work/tmtp                 # inside the box
    # unpack: programs/tmtp/original/*.tar.gz -> $W/unpack ; pypy -> $W/pypy ; pysvg zip -> $W/lib2src
    cp -r $W/unpack/tmtp-*/standalone $W/run2
    tools/sandbox $W -- bash $W/s/in.sh     # HOME inside the sandbox is $W/home: use full paths

in.sh:

    cd $W/run2
    export PYTHONPATH=$W/lib2src/pysvg-0.2.1/src
    $W/pypy/pypy2.7-v7.3.20-linux64/bin/pypy mkpattern --client=C.json --pattern=D.py --styles=tmtp_styles.json out.svg

Check a result: `rsvg-convert -w 700 out.svg -o out.png`. Scripts used: `$W/s`, `$W/mine` (work folder).
