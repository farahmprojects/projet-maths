"""
Partie B : séquences de longueur n ne contenant pas la lettre A
"""
from outils import demander_entier, afficher_resultat

ALPHABET = "CGT"  # on retire A de l'alphabet

def generate(genome, position, resultats):
    # Cas de base : la séquence est terminée
    if position == len(genome):
        resultats.append("".join(genome))
        return

    # Cas récursif : insérer les trois lettres autorisées
    for lettre in ALPHABET:
        genome[position] = lettre
        generate(genome, position + 1, resultats)

def ensemble_B(n):
    resultats = []
    generate([""] * n, 0, resultats)
    formule = 3 ** n  # 3 choix pour chacune des n positions
    return resultats, formule

if __name__ == "__main__":
    n = demander_entier("n = ")
    liste, formule = ensemble_B(n)
    afficher_resultat("B", liste, formule, n)
