from piece import *
def shirt(name, clicks):
    for c in clicks: click(*c); time.sleep(1.0)
    to_drawing(name, (658,398))
shirt('shirt-dress-back-inverted-pleat', [(451,468), (611,442)])
shirt('shirt-dress-sleeve', [(611,460)])
shirt('tshirt-front-chest-pocket', [(302,241), (451,366), (611,424)])
shirt('turtleneck-ribbed-front', [(302,259), (611,424)])
shot('sh1')
