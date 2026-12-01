"""
Partie A : toutes les séquences de longueur n, sans restriction
"""

from outils import demander_entier, afficher_resultat

ALPHABET = "ACGT"

def generate(genome, position, resultats):
    # Cas de base : la séquence est terminée
    if position == len(genome):
        resultats.append("".join(genome))
        return

    # Cas récursif : insérer les quatre lettres possibles
    for lettre in ALPHABET:
        genome[position] = lettre
        generate(genome, position + 1, resultats)

def ensemble_A(n):
    resultats = []
    generate([""] * n, 0, resultats)
    formule = 4 ** n  # 4 choix pour chacune des n positions
    return resultats, formule

if __name__ == "__main__":
    n = demander_entier("n = ")
    liste, formule = ensemble_A(n)
    afficher_resultat("A", liste, formule, n)
