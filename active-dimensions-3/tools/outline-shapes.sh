# draw each profile in the freshly started Outline and save it to D:\ (= $W/files)
. "$(dirname "$0")/env.sh"
A="bash $W/tools/act.sh"
shape(){ name=$1; key=$2; shift 2
  $A k:alt+f s:.4 k:n s:.6
  for p in "$@"; do $A c:$p s:.3; done
  $A s:.3 shot:o-$name k:alt+f s:.4 k:$key s:1.2 "t:D:\\$name.ad3" k:Return s:1
  ls -l $W/files/$name.ad3 2>/dev/null || { $A shot:fail-$name; echo "NOT written: $name"; $A k:Return s:.5; }
}
P=p R=s
shape square         $P 200,450 500,450 500,150 200,150
shape tall-triangle  $P 300,500 400,500 350,100
shape dodecagon      $P 450,300 430,375 375,430 300,450 225,430 170,375 150,300 170,225 225,170 300,150 375,170 430,225
shape cylinder       $R 5,200 250,200 250,400 5,400
shape frustum        $R 5,200 150,200 250,400 5,400
shape cone           $R 5,150 250,450 5,450
shape cone-low       $R 5,300 250,450 5,450
