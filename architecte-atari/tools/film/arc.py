"""L'Architecte's menus: titles are at y 9, entries 16 pixels apart from y 26 (a separator counts as a row)."""
MENUS = {'Plan': (85, 'Sauver|Ouvrir|Nouv|Bibl|Metrer|-|Quitter'), 'Elem': (135, 'Surf|Ligne|Cotations|Texte|Cercle|-|Composants|-|Fin'),
 'Comp': (185, 'Debuter|Dessiner|Finir'), 'Acte': (231, 'Points|Elements|Ensemble|-|Deplacer|Rotation|Miroir|Copier|Repeter|Supprimer|Haut|Brise'),
 'Vue': (275, 'Redessine|Totale|Diminuer|Aggrandir|Echelle'), 'Prsp': (327, 'Obs|Vise|Centre|Angle|-|Plan|Perspect|Axono|-|Origine|-|Sauver'),
 'Parm': (375, 'Voir|Cacher|Niv|Grille|Precision|Taille|HautTxt|HautElem|-|GrilleON|Hachures|PointAuto|Comp5|Texte|Cotes|PtRef|Librairie|PlanDirec|VoirComp'),
 'Impr': (423,'Imprimante|Plotter'),
 'Mode': (471, 'Clav|-|Arret')}
def menu(s, m, e, look=0.25, sec=None):
    x, names = MENUS[m]
    y = 26 + 16 * names.split('|').index(e)
    if s.pos()[1] < 40: s.move(s.p[0], 40, 0.2)
    s.move(x, 40, sec); s.move(x, 9, 0.2); s.wait(0.35); s.move(x + 5, y, 0.15 + (y - 9) / 600); s.wait(look); s.click(1, 10); s.wait(0.45)
