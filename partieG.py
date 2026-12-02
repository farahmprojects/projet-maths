"""
Partie G : séquences de longueur n contenant exactement k lettres
appartenant à {C, G}.
(n et k sont saisis par l'utilisateur, avec 0 <= k <= n.)
"""

from math import comb
from outils import demander_entier, afficher_resultat

ALPHABET = "ACGT"

def generate(genome, position, nb_CG, k, resultats):
    # Si on a déjà trop de lettres C/G, on arrête
    if nb_CG > k:
        return
    
    # Si on ne peut plus atteindre k lettres C/G,
    # on arrête également
    positions_restantes = len(genome) - position
    if nb_CG + positions_restantes < k:
        return

    # Cas de base : la séquence est terminée
    if position == len(genome):
        if nb_CG == k:
            resultats.append("".join(genome))
        return

    # Cas récursif : insérer les quatre lettres possibles
    for lettre in ALPHABET:
        genome[position] = lettre
        # On augmente le compteur uniquement pour C ou G
        if lettre == "C" or lettre == "G":
            generate(genome, position + 1, nb_CG + 1, k, resultats)
        else:
            generate(genome, position + 1, nb_CG, k, resultats)


def ensemble_G(n, k):
    # Vérification des valeurs
    if n < 0 or k < 0 or k > n:
        raise ValueError("Il faut 0 <= k <= n.")
    resultats = []
    generate([""] * n, 0, 0, k, resultats)
    # Formule : choix des k positions C/G,
    # puis 2 choix pour chaque position
    formule = comb(n, k) * (2 ** n)
    return resultats, formule
