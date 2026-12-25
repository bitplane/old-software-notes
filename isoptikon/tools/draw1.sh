cd ~/tmp/isoptikon-learn; export BOX=free PATH=$HOME/tmp/isoptikon-learn/tools:$PATH DISPLAY=:651
N(){ n=$1; shift; iso new off fill:no frame:navy textcol:black wid:2 style:0 "$@" off save:$n view:$n Emf D:-7.2,5.6:7.4,-5.9 w:.7 ex:$n.emf; }
fresh
N SHAPES seg D:-7,5:-4,4 line D:-3,5:-1,4 circle D:1,4:2,4 arc D:5,3:7,3 D:5,3:5,5 angle D:-4,2:-7,1 D:-6,2:-5,3 tri D:-3,1:-1,1 D:-1,1:-2,3 para D:0,0:2,0 D:2,0:3,2 screen D:4,0:7,2 rhomb D:-7,-3:-5,-3 D:-5,-3:-6,-1 trap D:-4,-3:-1,-3 D:-1,-3:-2,-1 Polygons D:2,-3:3,-3 Points K:5,-2
N STYLES wid:1 style:0 seg D:-7,5:-1,5 off style:1 seg D:-7,4.5:-1,4.5 off style:2 seg D:-7,4:-1,4 off style:3 seg D:-7,3.5:-1,3.5 off style:4 seg D:-7,3:-1,3 off style:0 wid:4 frame:red seg D:-7,2:-1,2 off wid:6 frame:green seg D:-7,1:-1,1 off frame:navy wid:2 fill:yellow circle D:2,4:3,4 off fill:lime tri D:4,3:7,3 D:7,3:5,5 off frame:no fill:cyan screen D:1,0:4,2 off frame:navy fill:red arc D:5,0:7,0 D:5,0:5,2 off fill:yellow angle D:-1,-1:-6,-2 D:-6,-2:-3,-5 off fill:teal Polygons D:2,-3:4,-3 off fill:magenta circle D:4,-3:6,-3
echo done
