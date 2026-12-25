cd ~/tmp/isoptikon-learn; export BOX=free PATH=$HOME/tmp/isoptikon-learn/tools:$PATH DISPLAY=:651
N(){ n=$1; shift; iso new off fill:no frame:navy textcol:black wid:2 style:0 "$@" off save:$n view:$n Emf D:-7.2,5.6:7.4,-5.9 w:.7 ex:$n.emf; }
fresh
N TEXTS Text D:-7,5:-2,4 "t:Left, plain" off px:18,113 px:141,113 Text D:-1,5:4,4 "t:Centre, bold" off px:18,113 px:41,113 px:165,113 textcol:red Text D:-7,3:-2,2 "t:Right, italic" off px:41,113 px:64,113 px:118,113 textcol:black Text D:-1,3:4,2 "t:Underlined" off px:64,113 px:87,113 Text D:-7,1:-2,0 "t:Struck out" off px:87,113 Text D:-1,1:4,-2 "t:Two lines," k:Return "t:the second one is longer than the box is wide" off px:402,113 w:.3 k:Down k:Down k:Down k:Return w:.3 Text D:-7,-2:-1,-4 "t:Bigger" off px:402,113 w:.3 k:Up k:Up k:Up k:Return
N CONSTRUCT circle D:-3,0:-1.5,0 circle D:3,1:5,1 segcommon K:-3,-1.5 K:3,3 seg D:-6,-4.5:6,-3.5 segorth K:0,-4 D:4,4:5,5
N THREETAN seg D:-6,-3:6,-2 seg D:-5,-4:-2,4 circle D:3,1:4,1 c3tan K:0,-2.5 K:-3.5,0 K:3,2
N CROSSINGS circle D:-2,0:1,0 circle D:2,1:4,1 seg D:-6,-2:6,3 Select K:-2,-3 K+:2,3 Intersection w:.6
N CURVES "$(echo 'CV:Real a = 3, b = 1.5; Point Oval(Real t) = (a*cos(t), b*sin(t));|0|2*pi|48|10|')" Select K:0,1.5 w:1 D:0,1.5:-3,4.5 off "CV:Real a = 2.5; Integer n = 3; Point Rose(Real t) = (a*cos(n*t)*cos(t), a*cos(n*t)*sin(t)) ;|0|3.2|60|10|" Select K:2.5,0 Rotate w:.5 
N GRAPHS "GR:Real a = 2, w = 1.5; Real Wave(Real x) = a*sin(w*x) + 1;|-4|3|40|10|" off "GR:Real Tang(Real x) = tan(x);|-4|4|60|5|"
N CUBICS ABCD D:-3,2:-1,2.5 D:1,-1:1.5,1 off Singular D:-6,-4:-4,-5 D:-4,-5:-2,-3
echo done
