start();
job3("solid-empty",function(){});
job3("solid-sketch",function(){ sketch(1,function(){ rect(0,0,30,20); }); });
job3("solid-box",function(){ extr(24,sketch(1,function(){ rect(5,0,30,20); }),12); });
job3("solid-box-15",function(){ extr(24,sketch(1,function(){ rect(5,0,30,20); }),15); });
job3("solid-plate",function(){ plate(); });
job3("solid-cylinder",function(){ extr(24,sketch(1,function(){ d.ksCircle(10,5,8,1); }),25); });
