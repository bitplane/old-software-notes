# the guide's first job, in freshly started programs
. "$(dirname "$0")/env.sh"
A="bash $W/tools/act.sh"
bash $W/tools/run.sh Outline; sleep 7
$A c:5,190 s:.4 c:250,420 s:.4 c:5,420 s:.4 shot:j1 k:alt+f k:s s:1 't:D:\job-cone.ad3' k:Return s:1.5
$A k:alt+f k:x s:1.5 shot:j2 w
bash $W/tools/run.sh Ad3cad; sleep 7
$A c:300,250 s:.5 k:ctrl+o s:1 't:D:\job-cone.ad3' k:Return s:1.5 shot:j3 c:15,260 s:.4 shot:j4 d:175,250,175,300 s:.8 shot:j5 c:57,324 s:.4 r:175,250 s:.8 c:230,266 s:1 shot:j6
$A c:175,250 k:Delete s:1 shot:j7 k:ctrl+z s:1 shot:j8 c:17,37 s:.6 c:40,172 s:1.2 shot:j9
