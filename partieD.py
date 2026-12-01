"""
Partie D : séquences de longueur n sans deux T consécutifs (pas de "TT").

Génération : même récursion que A, mais on n'ajoute un T que si la lettre
précédente n'est pas un T.

Formule : a(n) = 3*a(n-1) + 3*a(n-2), avec a(0) = 1 et a(1) = 4.
Justification : une séquence valide de longueur n se termine soit par une
lettre autre que T (3 choix) précédée d'une séquence valide de longueur n-1,
soit par un T, qui doit alors être précédé d'une lettre autre que T (3 choix)
elle-même précédée d'une séquence valide de longueur n-2.
Vérification : a(2) = 3*4 + 3*1 = 15 = 16 - 1 (seule "TT" est exclue).
"""