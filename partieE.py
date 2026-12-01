"""
Partie E : séquences de longueur n ne contenant pas le motif "TAG"
(comme sous-chaîne contiguë).

Génération : même récursion que A, mais on n'ajoute un G que si les deux
lettres précédentes ne sont pas "TA".

Formule : a(n) = 4*a(n-1) - a(n-3), avec a(0) = 1, a(1) = 4 et a(2) = 16.
Justification : on ajoute une lettre quelconque à une séquence valide de
longueur n-1 (4*a(n-1) possibilités), puis on retire celles qui créent un
"TAG" final. Elles sont de la forme u + "TAG" avec u valide de longueur n-3
(le motif TAG ne peut pas chevaucher une autre occurrence de lui-même),
donc il y en a a(n-3).
Vérification : a(3) = 4*16 - 1 = 63 = 64 - 1 (seule "TAG" est exclue).
"""