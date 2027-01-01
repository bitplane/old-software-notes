op('BOX','SCALE60',lambda:sc(2,60))
new(); block('OFF',8,8,16,12); sv('OFF')
def grp(g,f): 
    win(2); menu('Objects',g); f(); menu('Objects','Universe')
op('OFF','UROT90',lambda:(menu('Objects','Universe'),rot(2,90)))
op('OFF','GROT90',lambda:grp('Group',lambda:rot(2,90)))
op('OFF','USCALE60',lambda:(menu('Objects','Universe'),sc(2,60)))
op('OFF','GSCALE60',lambda:grp('Group',lambda:sc(2,60)))
op('OFF','OFFHOME',lambda:menu('Objects','Home'))
