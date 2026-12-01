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

from math import factorial
from outils import demander_entier, afficher_resultat

def generate(genome, position, restantes, resultats):
    # Cas de base : la séquence est terminée
    if position == len(genome):
        resultats.append("".join(genome))
        return
    
    # Cas récursif : placer une lettre s'il en reste
    for lettre in "ACGT":
        if restantes[lettre] > 0:
            genome[position] = lettre
            # On utilise une lettre
            restantes[lettre] -= 1
            generate(genome, position + 1, restantes, resultats)
            # On remet la lettre pour explorer les autres possibilités
            restantes[lettre] += 1


def ensemble_F():
    resultats = []
    # Nombre de lettres à placer
    restantes = {
        "A": 2,
        "C": 4,
        "G": 3,
        "T": 1
    }
    # La longueur est fixée à 10
    genome = [""] * 10
    generate(genome, 0, restantes, resultats)
    # Formule des permutations avec répétition
    formule = factorial(10) // (
        factorial(2)
        * factorial(4)
        * factorial(3)
        * factorial(1)
    )
    return resultats, formule


if __name__ == "__main__":
    liste, formule = ensemble_F()
    afficher_resultat("F", liste, formule, 10)