"""
Partie G : séquences de longueur n contenant exactement k lettres
appartenant à {C, G}.
(n et k sont saisis par l'utilisateur, avec 0 <= k <= n.)

Génération : récursion avec un compteur du nombre de lettres C/G déjà
placées ; on élague si ce nombre dépasse k, ou s'il ne peut plus atteindre k.

Formule : C(n, k) * 2^n.
Justification : on choisit les k positions occupées par un C ou un G
(C(n, k) façons), chacune a 2 choix (C ou G), soit 2^k ; les n-k autres
positions ont 2 choix (A ou T), soit 2^(n-k). Au total 2^k * 2^(n-k) = 2^n.
"""