# crop a screenshot of the canvas: shot.sh NAME [geometry]
S=$HOME/work/richpeace-garment-cad/shots
DISPLAY=:112 import -window root -crop ${2:-1131x860+84+83} +repage $S/$1.png
