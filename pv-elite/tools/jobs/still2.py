hand(); lap('start'); el(3); many('tray',[dict(id='TRAYS',dist=1,n=6,spacing=12)],pics=False); lap('trays'); shot('s4')
many('nozzle',[dict(id='FEED',dist=4,dia=3,angle=180,sched='SCH 40'),dict(id='RETURN',dist=0.5,dia=4,angle=0,sched='SCH 40')],pics=False); lap('nozzles')
el(2); many('nozzle',[dict(id='BOTTOM',dist=0,dia=2,angle=0,sched='SCH 40')],pics=False); el(6); many('nozzle',[dict(id='VAPOR',dist=0,dia=4,angle=0,sched='SCH 40')],pics=False); lap('end nozzles'); shot('s5')
