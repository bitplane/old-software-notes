# plans.sh - our own test drawings, one function each; positions are x,y in mm from the top left corner of an A4 sheet, y negative downwards
R=Draw.Rectangle
d_line() { tool Draw.Line 20,-30 120,-70; }
d_line_rev() { tool Draw.Line 120,-70 20,-30; }
d_polyline() { tool Draw.Polyline 30,-40 80,-55 70,-90 40,-75 60,-60; done_; }
d_polyfill() { params both bg:100,80,20; tool Draw.Polyline 30,-40 80,-55 70,-90 40,-75 60,-60; done_; }
d_corners() { tool Draw.Triangle 20,-20 60,-25 30,-50; tool Draw.Quadrangle 80,-20 125,-30 115,-55 75,-45; tool $R 140,-20 190,-45; tool Draw.Trapezium 20,-70 70,-75 60,-100 30,-97; tool Draw.Parallelogram 90,-70 130,-75 140,-100; }
d_circles() { tool Draw.Circle.Standard 40,-40 60,-40; tool Draw.Circle.3points 90,-30 120,-45 95,-60; tool Draw.Circle.Diameter 150,-30 180,-50; tool Draw.Circle.Ring 50,-110 75,-110 50,-95; }
d_arcs() { tool Draw.Circle.Arc 40,-60 60,-60 70,-60 45,-30; tool Draw.Circle.Arc3 100,-60 140,-50 115,-35; tool Draw.Circle.Sector 50,-130 75,-130 80,-120 40,-100; tool Draw.Circle.RingSector 140,-130 165,-130 155,-130 170,-120 130,-100; }
d_ellipses() { tool Draw.Ellipse.Standard 50,-40 80,-55; tool Draw.Ellipse.Rotated 140,-45 170,-30 135,-55; tool Draw.Ellipse.Any 60,-110 90,-100 70,-85; }
d_bezier() { tool Draw.BezierChain 30,-60 45,-20 90,-30 110,-70 150,-50; done_; }
d_spline() { tool Draw.Spline 30,-60 45,-20 90,-30 110,-70 150,-50; done_; }
d_arcchain() { tool Draw.ArcChain 30,-60 60,-40 90,-70 130,-60; done_; }
d_zigzag() { tool Draw.Zigzag 30,-40 100,-65; }
d_parabola() { tool Draw.Parabola.Standard 50,-80 60,-40 90,-60; tool Draw.Parabola.3points 110,-90 170,-80 135,-40; }
ol() { C Design.Outline; P $2; want 360x190; M k:$1; gone; shift 2; P "$@"; }            # outline: p polyline or b bezier, points
more() { M r:1000,800; want 370x250; M k:$1; gone; shift; [ "$1" ] && P "$@"; true; }      # go on with p, b or n, or a to accept
d_outline() { ol p 30,-40 100,-50 90,-100 40,-85; more a; }
d_ellarcs() { tool Draw.Ellipse.Arc 50,-50 85,-70 90,-50 40,-25; tool Draw.Ellipse.Sector 140,-50 175,-70 180,-50 130,-25; tool Draw.Ellipse.Ring 50,-120 90,-140 70,-130; tool Draw.Ellipse.RingSector 145,-120 185,-140 165,-130 180,-110 120,-110; }
d_polygon() { C Draw.Polyeder.Standard; want 360x140; M k:Home k:shift+End t:5 k:Return; gone; P 60,-60 85,-70 80,-90; C Draw.Polyeder.3points; want 360x140; M k:Return; gone; P 130,-40 155,-45 170,-60 175,-70; }
d_styles() { for i in 0 1 2 3 4 5 6 7 8 9 10; do params style:$i width:0.5; tool Draw.Line 20,$((-20-8*i)) 150,$((-23-8*i)); done; }
d_widths() { i=0; for w in 0.13 0.18 0.25 0.35 0.5 0.7 1.0 2.5 10; do params width:$w; tool Draw.Line 20,$((-20-12*i)) 150,$((-23-12*i)); i=$((i+1)); done; }
d_fills() { params both width:0.5 line:0,0,100 fg:100,50,0 bg:100,100,60; for i in 0 1 2 3 4 5 6; do params pat:$i; tool $R $((20+60*(i%3))),$((-20-45*(i/3))) $((65+60*(i%3))),$((-50-45*(i/3))); done; }
d_modes() { params fill bg:0,60,80; tool $R 10,-40 200,-60; params bg:100,20,0 fg:0,0,40 width:1; tool $R 20,-30 50,-75; params frame; tool $R 60,-30 90,-75; params both; tool $R 100,-30 130,-75; params clear pat:3; tool $R 140,-30 185,-75; }
three() { params both bg:100,0,0; tool $R 30,-30 90,-70; params bg:0,100,0; tool $R 60,-50 120,-90; params bg:0,0,100; tool Draw.Triangle 80,-20 140,-60 50,-85; }
d_order() { three; }
d_orderbk() { three; tool Selection.Select 140,-60; C Shape.Background; }
d_orderfr() { three; tool Selection.Select 30,-30; C Shape.Foreground; }
d_hole() { params both bg:0,60,20; ol p 30,-30 120,-40 110,-100 40,-90; more n 60,-50; want 360x190; M k:p; gone; P 90,-55 70,-80; more a; }
d_holerev() { params both bg:0,60,20; ol p 30,-30 120,-40 110,-100 40,-90; more n 60,-50; want 360x190; M k:p; gone; P 70,-80 90,-55; more a; }
d_star() { params both bg:80,0,60; ol p 80,-20 105,-100 35,-50 125,-50 55,-100; more a; }
d_nested() { params both bg:20,40,100; ol p 20,-20 150,-20 150,-120 20,-120; more n 40,-35; want 360x190; M k:p; gone; P 130,-35 130,-105 40,-105; more n 60,-50; want 360x190; M k:p; gone; P 100,-50 100,-90; more a; }
d_bezout() { params both bg:90,70,0; ol b 40,-60 60,-20 110,-25 130,-70; more a; }
d_mixout() { params both bg:90,70,0; ol p 40,-60 60,-30; more b 80,-10 110,-25 130,-70; more p 90,-100; more a; }
fld() { M $1 k:Home k:shift+End "t:$2"; }                                            # replace what a field holds
text() { C Design.LineEditor; want 460x250; fld 669,433 "$1"; fld 599,473 $3; fld 599,503 $4; for w in ${5//+/ }; do case $w in italic) M 766,474;; narrow) M 766,505;; esac; done; M 709,580; gone; P $2; }   # TEXT x,y HEIGHT ANGLE [italic+narrow]
d_text() { text "Lid 7" 30,-40 10 0; }
d_textang() { text "Lid 7" 30,-40 10 30; }
d_textnar() { text "Lid 7" 30,-40 10 0 narrow; }
d_textita() { text "Lid 7" 30,-40 10 0 italic; }
font() { C Design.Font; want 460x200; M 466,$((449+20*$1)) 809,515; gone; }          # 0 none, 1 DIN-Draft, 2 DIN-LQ, 3 own
layer() { C View.LayerStatus; want 540x400; M 500,$((469+16*($1-1))); [ "$2" ] && fld 564,358 "$2"; case $3 in hide) M 816,344;; freeze) M 747,366;; dye) M 747,388;; esac; M 850,615 850,575; gone; }   # number, name, hide|freeze|dye
scale() { C View.Scale; want 350x270; fld 534,577 $1; fld 634,577 $2; M 754,550; want 380x120; M k:i; gone; }
grid() { C View.AdjustGrid; want 440x370; M $1 699,640; gone; }
hatch() { C Special.HatchParameters; want 560x420; fld 514,568 $1; fld 514,598 $2; [ "$3" ] && { fld 784,568 $3; fld 784,598 $4; M 836,628; }; M 759,665; gone; }
sel() { tool Selection.Select "$@"; }
mir() { tool Draw.Triangle 40,-40 90,-50 50,-75; }
d_layers() { tool Draw.Line 20,-30 120,-40; layer 2 Plate; tool Draw.Line 20,-50 120,-60; layer 3 Bolts dye; tool Draw.Line 20,-70 120,-80; layer 1; }
d_layhide() { tool Draw.Line 20,-30 120,-40; layer 2 Plate; tool Draw.Line 20,-50 120,-60; layer 1; C View.LayerStatus; want 540x400; M 500,485 816,344 500,469 850,575; gone; }
d_scale50() { scale 1 50; tool Draw.Line 1000,-1500 6000,-3500; }
d_scale2() { scale 2 1; tool Draw.Line 10,-15 60,-35; }
d_a3land() { C View.SheetFormat; want 510x330; M 496,435 781,425 834,580; gone; tool Draw.Line 20,-30 120,-70; }
d_inches() { C View.Units; want 480x360; M 447,480 819,595; want 380x120; M k:i; gone; tool Draw.Line 1,-1 5,-3; }
d_origin() { tool View.SetOrigin 50,-100; tool Draw.Line 20,-30 120,-70; }
d_isogrid() { grid 476,585; tool Draw.Line 20,-30 120,-70; }
d_details() { C Edit.DrawingDetails; want 560x390; fld 699,373 "Title words"; fld 699,403 "Topic words"; M 699,579 "t:Comment words" 759,650; gone; tool Draw.Line 20,-30 120,-70; }
d_hatch() { mir; sel 40,-40; C Special.Hatch.Union; }
d_hatch2() { hatch 5 30 8 100; mir; sel 40,-40; C Special.Hatch.Union; }
d_hatchhol() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Draw.Circle.Standard 65,-60 80,-60; sel 30,-30 80,-60; C Special.Hatch.Difference; }
d_group() { mir; tool Draw.Line 20,-100 120,-130; tool Draw.Circle.Standard 150,-50 165,-50; sel 40,-40 20,-100; C Selection.BuildGroup; }
d_lock() { mir; sel 40,-40; C Shape.Lock; }
d_dimdist() { font 0; tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; }
d_dimfont() { tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; }
d_dimlines() { tool Special.DimLine.Straight 30,-40 120,-60; tool Special.DimLine.Curved 60,-110 95,-110 90,-90 30,-95; }
none() { C Selection.AreaDeselect.All; M w:.3; }     # nothing selected any more
d_moved() { mir; sel 40,-40; tool Shape.Move 40,-40 90,-80; }
d_copied() { mir; sel 40,-40; tool Shape.Copy 40,-40 90,-80; }
d_layhide() { tool Draw.Line 20,-30 120,-40; layer 2 Plate; tool Draw.Line 20,-50 120,-60; layer 1; C View.LayerStatus; want 540x400; M 500,485 816,344 850,615 500,469 850,575; gone; }
d_base() { mir; }
over() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Draw.Circle.Standard 100,-60 135,-60; sel 30,-30 135,-60; }
d_hatchuni() { over; C Special.Hatch.Union; none; }
d_hatchint() { over; C Special.Hatch.Intersection; none; }
d_hatchdif() { over; C Special.Hatch.Difference; none; }
d_hatchhol() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Draw.Circle.Standard 65,-60 80,-60; sel 30,-30 80,-60; C Special.Hatch.Difference; none; }
d_hatch() { mir; sel 40,-40; C Special.Hatch.Union; none; }
d_hatch2() { hatch 5 30 8 100; mir; sel 40,-40; C Special.Hatch.Union; none; }
d_group() { mir; tool Draw.Line 20,-100 120,-130; tool Draw.Circle.Standard 150,-50 165,-50; sel 40,-40 20,-100; C Selection.BuildGroup; none; }
d_group2() { mir; tool Draw.Line 20,-100 120,-130; tool Draw.Circle.Standard 150,-50 165,-50; sel 40,-40 20,-100; C Selection.BuildGroup; none; sel 40,-40 165,-50; C Selection.BuildGroup; none; }
d_moved() { mir; sel 40,-40; tool Shape.Move 40,-40 90,-80; none; }
d_copied() { mir; sel 40,-40; tool Shape.Copy 40,-40 90,-80; none; }
d_dimrad() { tool Special.Dimension.Radius 60,-70 90,-70 40 75,-60 75,-58; }
d_dimdia() { tool Special.Dimension.Diameter 40,-70 90,-70 30 70,-50 70,-48; }
d_dimang() { tool Special.Dimension.Angle 40,-90 100,-90 90,-50 80,-60 80,-58; }
d_dimarc() { tool Special.Dimension.ArcLength 60,-90 90,-90 95,-80 40,-60 70,-50 70,-45; }
d_mdist() { font 0; tool Special.Measure.Distance 30,-60 120,-80 75,-50; }
tang() { C Design.Parameters; want 360x190; M $1 644,550; gone; }
d_tangeq() { params both bg:90,70,0; tang 537,475; ol b 40,-60 60,-20 110,-25 130,-70; more a; }
d_tangany() { params both bg:90,70,0; tang 537,505; ol b 40,-60 60,-20 110,-25 130,-70; more a; }
sel2() { M 13,214; sel "$@"; M 13,189; }              # secondary selection, then back to primary
over() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Draw.Circle.Standard 100,-60 135,-60; sel 30,-30; sel2 135,-60; }
none() { C Selection.AreaDeselect.All; M w:.3; M 13,214; C Selection.AreaDeselect.All; M w:.3 13,189; }
d_hatchhol() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Draw.Circle.Standard 65,-60 80,-60; sel 30,-30; sel2 80,-60; C Special.Hatch.Difference; none; }
truew() { C View.DisplayModes; want 500x280; M 555,422 828,553; gone; }             # show real line widths
mix() { tool Draw.Circle.Standard 50,-50 65,-50; tool $R 80,-30 120,-60; tool Draw.Circle.Arc 150,-60 170,-60 180,-60 150,-35; tool Draw.Ellipse.Standard 50,-100 70,-110; tool Draw.Line 90,-90 130,-110; sel 65,-50 80,-30 170,-60 70,-100 90,-90; }
d_mix() { mix; none; }
d_mixsheer() { mix; tool Shape.Sheer.Horizontal 100,-80 70; none; }
d_mixrot() { mix; tool Shape.Rotate.Any 100,-80 25; none; }
d_mixrefl() { mix; tool Shape.Reflect.Line 20,-130 180,-150; none; }
d_mixscal() { mix; C Shape.Scale.Percent; want 420x260; fld 620,538 150; fld 620,578 50; M 789,545; gone; none; }
d_crotate() { mir; sel 40,-40; tool Construction.MultipleCopy.Rotation 100,-100; want 360x140; M k:Home k:shift+End t:5 k:Return; gone; none; }
d_cdist() { mir; sel 40,-40; tool Construction.MultipleCopy.Distance 40,-40 100,-120 40,-40; want 560x424; fld 560,338 3; M 759,663; gone; none; }
d_divide() { tool Construction.Division.Distance 20,-100 140,-130; want 560x424; fld 560,338 5; M 759,663; gone; }
d_marks() { tool Construction.Mark 30,-40 80,-55 50,-90; }
two() { tool Draw.Line 30,-90 120,-100; tool Draw.Line 110,-120 100,-30; sel 30,-90 100,-30; }
d_corner() { two; none; }
d_round() { two; C Construction.Round; want 380x140; M k:Home k:shift+End t:15 k:Return; gone; none; }
d_chamfer() { two; C Construction.Chamfer; want 380x180; M k:Home k:shift+End t:20 k:Tab k:Home k:shift+End t:30 k:Return; gone; none; }
symbol() { C Library.New; w=$(box); [ "$w" ] && M k:Return; tool Library.ReadSymbol $1; want 410x410; M 590,356 "t:$2" 784,539; gone; }
d_symbol() { params both bg:60,80,100; mir; tool Draw.Line 40,-40 70,-90; sel 40,-40 70,-90; symbol 40,-40 "Flag"; C Library.InsertSymbol; sleep .5; echo "insert box $(box)"; import -window root PNG8:shots/ins.png; M k:Return; gone; P 120,-60; none; }
addt() { C Special.AdditionalTexts; want 500x180; [ "$1" ] && fld 460,481 "$1"; [ "$2" ] && fld 699,481 "$2"; [ "$3" ] && fld 819,461 "$3"; [ "$4" ] && fld 819,501 "$4"; M 728,545; gone; }
d_dimtext() { tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; sel 30,-60; addt "ab" "cd" "+0.2" "-0.1"; none; }
d_dimscal() { tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; sel 30,-60; C Shape.Scale.Percent; want 420x260; fld 620,538 50; fld 620,578 50; M 789,545; gone; none; }
d_mcoord() { C Special.Measure.Coordinates; P 30,-60 80,-40; }
d_link() { params both bg:0,60,20; ol p 30,-30 120,-40 110,-100 40,-90; more a; ol p 60,-50 90,-55 70,-80; more a; sel 30,-30 60,-50; C Design.Link; none; }
d_unlink() { params both bg:0,60,20; ol p 30,-30 120,-40 110,-100 40,-90; more n 60,-50; want 360x190; M k:p; gone; P 90,-55 70,-80; more a; sel 30,-30; C Design.Separate; none; }
d_reshalf() { two; C Construction.Resolve; none; }
d_resolve() { tool $R 30,-30 90,-70; ol b 40,-110 60,-80 110,-85 130,-130; more a; sel 30,-30 40,-110; C Construction.Resolve; none; }
d_widths() { local i=0 w; for w in 0.13 0.18 0.25 0.35 0.5 0.7 1.0 2.5 10; do params width:$w; tool Draw.Line 20,$((-20-12*i)) 150,$((-23-12*i)); i=$((i+1)); done; truew; }
d_round() { two; C Construction.Round; want 380x140; M k:Home k:shift+End t:15 k:Return; gone; P 98,-90; none; }
d_chamfer() { two; C Construction.Chamfer; want 380x180; M k:Home k:shift+End t:20 k:Tab k:Home k:shift+End t:30 k:Return; gone; P 98,-90; none; }
savempi() { C File.SaveAs; want 420x340; M 620,496 w:.6 457,629; fld 519,388 $1; M k:Return w:1; ls -la w | grep -i $1; }
newsym() { tool Library.ReadSymbol $1; want 410x410; fld 590,356 "$2"; M 784,539; gone; }
putsym() { C Library.InsertSymbol; want 560x420; fld 785,328 $1; fld 805,358 $2; fld 805,388 $3; M 764,669; gone; P $4; }    # number factor angle x,y
dimpar() { C Special.DimParameters; want 540x440; M "$@" 849,635; gone; }
d_dimcent() { dimpar 416,580; tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; }
d_dimclose() { dimpar 416,610; tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; }
d_dimnoex() { dimpar 416,420; tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; }
d_dimwide() { params width:1 line:0,0,100 style:3; tool Special.Dimension.Distance 30,-60 120,-80 75,-40 75,-38; }
d_dimscale() { scale 1 50; tool Special.Dimension.Distance 1500,-3000 6000,-4000 3750,-2000 3750,-1900; }
d_free() { C Design.Freehand; M w:.3; }
d_mrad() { font 0; tool Special.Measure.Radius 60,-70 90,-70 75,-60; }
d_round() { two; C Construction.Round; want 380x140; M k:Home k:shift+End t:15 k:Return; gone; M 641,372 w:.5; none; }
d_chamfer() { two; C Construction.Chamfer; want 380x180; M k:Home k:shift+End t:20 k:Tab k:Home k:shift+End t:30 k:Return; gone; M 641,372 w:.5; none; }
at() { local q=$1; echo "$(python3 -c "print('%d,%d'%(373+2.74*${q%,*}, 125.6-2.74*(${q#*,})))")"; }      # millimetres to the screen, in the opening view
d_free() { C Design.Freehand; M drag:$(at 30,-40):$(at 50,-30):$(at 70,-45):$(at 90,-80):$(at 120,-60) w:.5; echo "free box: $(box)"; }
d_free() { C Design.Freehand; M drag:$(at 30,-40):$(at 50,-30):$(at 70,-45):$(at 90,-80):$(at 120,-60) w:.5; done_; }
d_round() { two; C Construction.Round; want 380x140; M k:Home k:shift+End t:15 k:Return; gone; M m:700,600 k:BackSpace w:.3 k:Return w:.3; none; }
d_chamfer() { two; C Construction.Chamfer; want 380x180; M k:Home k:shift+End t:20 k:Tab k:Home k:shift+End t:30 k:Return; gone; M m:700,600 k:BackSpace w:.3 k:Return w:.3; none; }
pick() { local i; M m:700,600; for i in $(seq $1); do M k:BackSpace; done; M k:Return w:.2 700,600 w:.4; [ "$(box)" ] && { echo "pick: box $(box)"; exit 1; }; true; }     # choose variant number N+1 and apply it
d_round() { two; C Construction.Round; want 380x140; M k:Home k:shift+End t:15 k:Return; gone; pick 1; none; }
d_chamfer() { two; C Construction.Chamfer; want 380x180; M k:Home k:shift+End t:20 k:Tab k:Home k:shift+End t:30 k:Return; gone; pick 1; none; }
d_trim() { tool Draw.Line 30,-90 120,-100; tool Draw.Line 110,-120 100,-30; sel 30,-90; tool Construction.TrimLine.Line 110,-120 100,-30; pick 0; none; }
d_tangent() { tool Draw.Circle.Standard 50,-60 70,-60; tool Draw.Circle.Standard 130,-80 170,-80; C Construction.Tangent.Outside; P 50,-60 20 130,-80 40; pick 0; }
d_circlein() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Construction.Circle.In 30,-30 130,-45 45,-110; }
d_circum() { tool Draw.Triangle 30,-30 130,-45 45,-110; tool Construction.Circle.Circum 30,-30 130,-45 45,-110; }
d_mrad() { font 0; tool Special.Measure.Radius 60,-70 90,-70 20 75,-60; }
d_kite() { scale 1 10; local T=Draw.Triangle; params both bg:90,20,10; tool $T 1050,-300 600,-750 1050,-750; params bg:100,80,0; tool $T 1050,-300 1500,-750 1050,-750; params bg:0,40,70; tool $T 600,-750 1050,-750 1050,-1700; params bg:0,60,40; tool $T 1500,-750 1050,-750 1050,-1700; params frame width:0.7; tool Draw.Line 1050,-300 1050,-1700; tool Draw.Line 600,-750 1500,-750; tool Draw.BezierChain 1050,-1700 950,-1900 1250,-2000 1050,-2200; done_; tool Special.Dimension.Distance 600,-750 1500,-750 1050,-200 1050,-190; }
d_valve() { params both bg:90,75,30; ol p 60,-60 95,-60 95,-95 80,-110 80,-150 60,-150 60,-125 45,-125 45,-85 60,-85; more a; sel 60,-60; M m:1100,800 k:F7 w:.3; tool Shape.Reflect.Line 105,-50 105,-160; M m:1100,800 k:F7 w:.3; C Selection.Area.All; C Special.Hatch.Union; none; params bg:10,10,10; tool $R 88,-112 122,-122; params bg:60,80,100; tool $R 80,-122 130,-150; tool Special.Dimension.Distance 80,-150 130,-150 105,-170 105,-168; }
