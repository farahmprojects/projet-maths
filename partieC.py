"""
Partie C : séquences de longueur n avec un nombre impair de A
"""

from outils import demander_entier, afficher_resultat

ALPHABET = "ACGT"

def generate(genome, position, resultats):
    # Cas de base : la séquence est terminée -> on garde si nb de A impair
    if position == len(genome):
        if genome.count("A") % 2 == 1:
            resultats.append("".join(genome))
        return

    # Cas récursif : insérer les quatre lettres possibles
    for lettre in ALPHABET:
        genome[position] = lettre
        generate(genome, position + 1, resultats)

def ensemble_C(n):
    resultats = []
    generate([""] * n, 0, resultats)
    # Total 4^n = (nb pair de A) + (nb impair de A) et
    # 2^n = (nb pair) - (nb impair) (développement de (3+1)^n et (3-1)^n)
    formule = (4 ** n - 2 ** n) // 2
    return resultats, formule

if __name__ == "__main__":
    n = demander_entier("n = ")
    liste, formule = ensemble_C(n)
    afficher_resultat("C", liste, formule, n)