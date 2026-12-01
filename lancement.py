from outils import demander_entier, afficher_resultat
from partieA import ensemble_A
from partieB import ensemble_B
from partieC import ensemble_C
from partieD import ensemble_D
from partieE import ensemble_E
from partieF import ensemble_F
from partieG import ensemble_G

ENSEMBLES = {
    "A": ensemble_A,
    "B": ensemble_B,
    "C": ensemble_C,
    "D": ensemble_D,
    "E": ensemble_E,
    #"F": ensemble_F, il ne faut pas les lancer 
    #"G": ensemble_G, les lancer séparemment 
}

def lancer_n(nom):
    # A à E : seulement n à demander
    n = demander_entier("n = ")
    liste, formule = ENSEMBLES[nom](n)
    afficher_resultat(nom, liste, formule, n)


def lancer_F():
    # F : rien à demander, n = 10 est fixé
    liste, formule = ensemble_F()
    afficher_resultat("F", liste, formule, 10)

def lancer_G():
    # G : il faut n et k, avec k <= n
    n = demander_entier("n = ")
    k = demander_entier("k = ")
    while k > n:
        print("k doit être <= n.")
        k = demander_entier("k = ")
    liste, formule = ensemble_G(n, k)
    afficher_resultat("G", liste, formule, n)


def lancer(nom):
    # Point d'entrée : lance la bonne partie selon la lettre
    if nom in ENSEMBLES:
        lancer_n(nom)
    elif nom == "F":
        lancer_F()
    elif nom == "G":
        lancer_G()
    else:
        print("Choix invalide.")