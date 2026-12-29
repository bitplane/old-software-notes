cd ~/work/zpcad-atari/unpack
for n in 398 399; do d=d1; [ $n = 399 ] && d=d2
  cp PDATS$n.msa $d/disk.msa; (cd $d && hmsa disk.msa >/dev/null; MTOOLS_SKIP_CHECK=1 mcopy -s -n -i disk.st '::*' . ; find . -type f | xargs ls -l); done
(cd arj && 7z x -y ../zpcad_10.arj >/dev/null || unar ../zpcad_10.arj >/dev/null; find . -type f | xargs ls -l)
