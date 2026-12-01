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

from outils import demander_entier, afficher_resultat

ALPHABET = "ACGT"

def generate(genome, position, resultats):
    if position == len(genome):
        resultats.append("".join(genome))
        return

    for lettre in ALPHABET:
        # on saute G si les deux lettres précédentes sont "T" puis "A"
        if (lettre == "G" and position >= 2
                and genome[position - 2] == "T" and genome[position - 1] == "A"):
            continue
        genome[position] = lettre
        generate(genome, position + 1, resultats)

def formule_E(n):
    # a(0) = 1, a(1) = 4, a(2) = 16, a(n) = 4*a(n-1) - a(n-3)
    if n <= 2:
        return 4 ** n
    a = [1, 4, 16]
    for i in range(3, n + 1):
        a.append(4 * a[i - 1] - a[i - 3])
    return a[n]

def ensemble_E(n):
    resultats = []
    generate([""] * n, 0, resultats)
    return resultats, formule_E(n)

if __name__ == "__main__":
    n = demander_entier("n = ")
    liste, formule = ensemble_E(n)
    afficher_resultat("E", liste, formule, n)