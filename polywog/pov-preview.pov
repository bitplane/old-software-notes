#version 3.7;
global_settings { assumed_gamma 1.0 }
background { color rgb <0.11, 0.15, 0.20> }
camera {
  location <216, 174, -272>
  look_at <0, 0, 0>
  angle 35
}
light_source { <80, 210, -210> color rgb <1, 1, 1> }
light_source { <-170, 40, 85> color rgb <0.35, 0.35, 0.35> }
#ifdef (EmptyCube)
  #include "cube.pov"
#else
  #include "cube-tri.pov"
#end
