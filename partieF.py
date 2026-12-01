"""
Partie F : séquences de longueur 10 contenant exactement 2 A, 4 C, 3 G et 1 T.
(n est fixé : il n'y a pas de saisie.)

Génération : récursion avec un compteur de lettres restantes pour chaque
lettre ; on n'ajoute une lettre que s'il en reste à placer.

Formule : 10! / (2! * 4! * 3! * 1!) = 12 600.
Justification : permutations avec répétition. Il y a 10! ordres possibles
des 10 lettres, et on divise par les permutations des lettres identiques
(2! pour les A, 4! pour les C, 3! pour les G, 1! pour le T).
"""