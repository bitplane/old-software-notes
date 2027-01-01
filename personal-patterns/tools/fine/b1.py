from piece import *
for name, g, i in [('sloper-back-basic','back','basic'), ('sloper-front-vneck','front','vneck'), ('sloper-front-armhole-dart','front','armholedart'),
                   ('sloper-front-waist-underarm-dart','front','waistunderarm'), ('sloper-front-princess','front','princess'),
                   ('sloper-front-kimono','front','kimono'), ('sloper-sleeve-basic','sleeve','basic'), ('sloper-sleeve-gathered-short','sleeve','gatheredshort'),
                   ('sloper-skirt-straight-front','skirt','straight-front'), ('sloper-skirt-aline-back','skirt','aline-back')]:
    sloper(name, g, i)
