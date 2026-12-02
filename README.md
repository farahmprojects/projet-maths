# Projet de combinatoire : génération de séquences ADN

**Réalisé par :**
- Naira Awadin
- Farah Moutaki

## Présentation du projet

Ce projet consiste à étudier différentes propriétés combinatoires des séquences ADN.

Une séquence ADN est un mot composé de quatre lettres :

- A : Adénine
- C : Cytosine
- G : Guanine
- T : Thymine

L'objectif est de développer un programme Python permettant de générer toutes les séquences ADN appartenant à différents ensembles, puis de calculer leur nombre de deux manières :

1. Par comptage des séquences générées.
2. À l'aide d'une formule mathématique.

Le programme utilise principalement la récursion pour construire les séquences et appliquer les différentes contraintes.

## Organisation du projet

Le projet est organisé en plusieurs fichiers Python :

```text
projet-maths/
│
├── main.py
├── lancement.py
├── outils.py
│
├── partieA.py
├── partieB.py
├── partieC.py
├── partieD.py
├── partieE.py
├── partieF.py
└── partieG.py
```

### Rôle des fichiers

| Fichier | Description |
|---|---|
| `main.py` | Programme principal et menu de sélection |
| `lancement.py` | Gestion du lancement des différentes parties |
| `outils.py` | Fonctions communes de saisie et d'affichage |
| `partieA.py` | Génération des séquences de la partie A |
| `partieB.py` | Génération des séquences de la partie B |
| `partieC.py` | Génération des séquences de la partie C |
| `partieD.py` | Génération des séquences de la partie D |
| `partieE.py` | Génération des séquences de la partie E |
| `partieF.py` | Génération des séquences de la partie F |
| `partieG.py` | Génération des séquences de la partie G |

## Description des différentes parties

### Partie A — Séquences sans restriction

On génère toutes les séquences ADN de longueur n, sans aucune restriction.

Chaque position peut contenir l'une des quatre lettres A, C, G ou T.

Formule :

\[
4^n
\]

### Partie B — Séquences sans lettre A

On génère toutes les séquences ADN de longueur n ne contenant pas la lettre A.

Les lettres autorisées sont C, G et T.

Formule :

\[
3^n
\]

### Partie C — Nombre impair de lettres A

On génère toutes les séquences ADN de longueur n contenant un nombre impair de lettres A.

Formule :

\[
\frac{4^n-2^n}{2}
\]

### Partie D — Absence de deux T consécutifs

On génère toutes les séquences ADN de longueur n ne contenant pas deux lettres T consécutives.

La génération récursive empêche l'ajout d'un T lorsqu'un T se trouve déjà à la position précédente.

Formule :

\[
a(0)=1,\quad a(1)=4
\]

\[
a(n)=3a(n-1)+3a(n-2)
\]

### Partie E — Absence du motif TAG

On génère toutes les séquences ADN de longueur n ne contenant pas le motif TAG comme sous-chaîne contiguë.

La génération récursive empêche l'ajout d'un G lorsque les deux lettres précédentes sont T puis A.

Formule :

\[
a(0)=1,\quad a(1)=4,\quad a(2)=16
\]

\[
a(n)=4a(n-1)-a(n-3)
\]

### Partie F — Composition fixée

On génère toutes les séquences ADN de longueur 10 contenant exactement :

- 2 lettres A ;
- 4 lettres C ;
- 3 lettres G ;
- 1 lettre T.

La longueur étant fixée à 10, aucune saisie n'est nécessaire.

Formule :

\[
\frac{10!}{2!\times4!\times3!\times1!}
=12600
\]

Cette partie utilise une récursion avec un compteur du nombre de lettres restantes à placer.

### Partie G — Nombre exact de lettres C ou G

On génère toutes les séquences ADN de longueur n contenant exactement k lettres appartenant à l'ensemble {C, G}.

L'utilisateur saisit n et k, avec :

\[
0\leq k\leq n
\]

La génération récursive utilise un compteur du nombre de lettres C ou G déjà placées. Elle s'arrête lorsqu'une séquence ne peut plus respecter la contrainte.

Formule :

\[
\binom{n}{k}\times2^n
\]

## Fonctionnement du programme

Le programme principal propose un menu permettant de choisir l'ensemble à étudier.

L'utilisateur peut sélectionner une partie de A à G ou quitter le programme avec Q.

Selon la partie choisie :

- A à E : l'utilisateur saisit n.
- F : aucune saisie n'est nécessaire.
- G : l'utilisateur saisit n et k.

Le programme génère ensuite les séquences, calcule leur nombre par comptage et par formule, puis affiche les résultats.

## Installation et utilisation

### Prérequis

- Python 3
- Tous les fichiers du projet placés dans le même dossier

Aucune bibliothèque externe n'est nécessaire.

### Lancement du programme

Depuis le terminal, se placer dans le dossier du projet puis exécuter :

```bash
python main.py
```

Si nécessaire, utiliser :

```bash
python3 main.py
```

Le menu apparaît alors :

```text
Ensemble à étudier (A à G, Q pour quitter) :
```

Il suffit de saisir la lettre correspondant à la partie souhaitée.

## Vérification des résultats

Pour chaque partie, le programme affiche :

- la liste des séquences lorsque leur nombre est suffisamment petit ;
- le nombre de séquences obtenu par comptage ;
- le nombre de séquences obtenu par formule ;
- un message indiquant si les deux résultats concordent.

La liste est affichée uniquement lorsque n est inférieur ou égal au seuil défini dans `outils.py`, afin d'éviter un affichage trop long.

## Conclusion

Ce projet permet d'appliquer les méthodes de combinatoire à la génération de séquences ADN.

Il met en œuvre la récursion, les contraintes de génération, les permutations avec répétition et les coefficients binomiaux.

La comparaison entre le comptage informatique et les formules mathématiques permet de vérifier la cohérence des résultats obtenus.