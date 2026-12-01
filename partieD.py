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

from outils import demander_entier, afficher_resultat

ALPHABET = "ACGT"

def generate(genome, position, resultats):
    if position == len(genome):
        resultats.append("".join(genome))
        return

    for lettre in ALPHABET:
        # on saute T si la lettre précédente est déjà un T
        if lettre == "T" and position > 0 and genome[position - 1] == "T":
            continue
        genome[position] = lettre
        generate(genome, position + 1, resultats)


def formule_D(n):
    # a(0) = 1, a(1) = 4, a(n) = 3*a(n-1) + 3*a(n-2)
    if n == 0:
        return 1
    avant, courant = 1, 4  # a(0), a(1)
    for _ in range(n - 1):
        avant, courant = courant, 3 * courant + 3 * avant
    return courant


def ensemble_D(n):
    resultats = []
    generate([""] * n, 0, resultats)
    return resultats, formule_D(n)

if __name__ == "__main__":
    n = demander_entier("n = ")
    liste, formule = ensemble_D(n)
    afficher_resultat("D", liste, formule, n)
