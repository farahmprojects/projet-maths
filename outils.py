"""
Fonctions communes à toutes les parties du projet
"""

SEUIL_AFFICHAGE = 6  # la liste n'est affichée que si n <= SEUIL_AFFICHAGE

def demander_entier(message, minimum=0):
    """Demande un entier >= minimum à l'utilisateur (redemande si invalide)."""
    while True:
        try:
            valeur = int(input(message))
            if valeur >= minimum:
                return valeur
        except ValueError:
            pass
        print(f"Merci d'entrer un entier >= {minimum}.")

def afficher_resultat(nom, liste, formule, n):
    """Affiche la liste (si pas trop longue), le comptage et la formule."""
    if n <= SEUIL_AFFICHAGE:
        print(f"Séquences de l'ensemble {nom} :")
        print(", ".join(liste) if liste else "(aucune)")
    else:
        print(f"(n > {SEUIL_AFFICHAGE} : liste non affichée, trop longue)")
    print(f"Nombre par comptage : {len(liste)}")
    print(f"Nombre par formule  : {formule}")
    if len(liste) == formule:
        print("Les deux résultats concordent")
    else:
        print("Les deux résultats sont différents !")
