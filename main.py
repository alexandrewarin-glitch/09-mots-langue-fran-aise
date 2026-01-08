"""
Module d'analyse de corpus lexical.

Ce module permet de charger un fichier de mots et d'effectuer des recherches
basées sur la longueur, la présence de sous-chaînes, ou des motifs
de début et de fin.
"""

#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires


def read_data(filename: str) -> list[str]:
    """
    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[290761]
    'sans'
    >>> mots[166128]
    'gloire'
    """
    with open(filename, mode='r', encoding='utf-8') as f:
        return [line.strip() for line in f]


def ensemble_mots(filename: str) -> set[str]:
    """retourne les mots contenus dans filename

    Args:
        filename (str): nom du fichier

    Returns:
        set[str]: la liste des mots (sous forme d'ensemble)

    >>> mots = ensemble_mots(FILENAME)
    >>> isinstance(mots, set)
    True
    >>> len(mots)
    336531
    >>> "glomérules" in mots
    True
    >>> "glycosudrique" in mots
    False
    """
    return set(read_data(filename))


def mots_de_n_lettres(mots: set[str], n: int) -> set[str]:
    """retourne le sous ensemble des mots de n lettres

    Args:
        mots (set[str]): ensemble de mots
        n (int): nombre de lettres

    Returns:
        set[str]: sous ensemble des mots de n lettres

    >>> mots = ensemble_mots(FILENAME)
    >>> m15 = mots_de_n_lettres(mots, 15)
    >>> isinstance(m15, set)
    True
    >>> len(m15)
    8730
    >>> list({ len(mots_de_n_lettres(mots,i)) for i in range(15,26)})
    [4418, 2, 4, 2120, 42, 11, 205, 977, 437, 8730, 94]
    >>> sorted(list(mots_de_n_lettres(mots,23)))[0]
    'constitutionnalisassent'
    >>> sorted(list(mots_de_n_lettres(mots,24)))
    ['constitutionnalisassions', 'constitutionnaliseraient', \
'hospitalo-universitaires', 'oto-rhino-laryngologiste']
    >>> sorted(list(mots_de_n_lettres(mots,25)))
    ['anticonstitutionnellement', 'oto-rhino-laryngologistes']
    """
    return {m for m in mots if len(m) == n}


def mots_avec(mots: set[str], s: str) -> set[str]:
    """retourne le sous ensemble des mots incluant la lettre (ou chaine) s

    Args:
        mots (set[str]): ensemble de mots
        s (str): chaine de caractères à inclure

    Returns:
        set[str]: sous ensemble des mots incluant la chaine de caractères s

    >>> mots = ensemble_mots(FILENAME)
    >>> mk = mots_avec(mots, 'k')
    >>> isinstance(mk, set)
    True
    >>> len(mk)
    1621
    >>> sorted(list(mk))[35:74:7]
    ['ankyloseraient', 'ankyloserons', 'ankylostome', 'ankylosée', \
'ashkénaze', 'bachi-bouzouks']
    >>> sorted(list(mk))[147:359:38]
    ['black', 'blackboulèrent', 'cheikhs', 'cokéfierais', 'dock', 'dénickeliez']
    >>> sorted(list(mk))[999::122]
    ['képi', 'nickela', 'parkérisiez', 'semi-coke', 'stockais', 'week-end']
    """
    return {m for m in mots if s in m}


def cherche1(mots: set[str], start: str, stop: str, n: int) -> set[str]:
    """retourne le sous ensemble des mots de n lettres commençant par start
    et finissant par stop

    Args:
        mots (set[str]): ensemble de mots
        start (str): première lettre
        stop (str): dernière lettre
        n (int): nombre de lettres

    Returns:
        set[str]: sous ensemble des mots de n lettres commençant par start
                  et finissant par stop

    >>> mots = ensemble_mots(FILENAME)
    >>> m_z = cherche1(mots, 'z', 'z', 7)
    >>> isinstance(m_z, set)
    True
    >>> len(m_z)
    10
    >>> sorted(list(m_z))[4:7]
    ['zinguez', 'zippiez', 'zonerez']
    """
    return {
        m for m in mots
        if len(m) == n and m.startswith(start) and m.endswith(stop)
    }


def cherche2(mots: set[str], lstart: str | list[str], lmid: str | list[str],
             lstop: str | list[str], nmin: int, nmax: int) -> set[str]:
    """effectue une recherche complexe dans un ensemble de mots

    Args:
        mots (set[str]): ensemble de mots
        lstart (str | list[str]): préfixe(s)
        lmid (str | list[str]): chaine(s) intermédiaire(s)
        lstop (str | list[str]): suffixe(s)
        nmin (int): nombre de lettres minimum
        nmax (int): nombre de lettres maximum

    Returns:
        set[str]: retourne le sous ensemble des mots correspondants aux critères

    >>> mots = ensemble_mots(FILENAME)
    >>> mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    >>> isinstance(mab17ez, set)
    True
    >>> len(mab17ez)
    1
    >>> mab17ez
    {'alphabétisassiez'}
    """
    t_start = tuple(lstart) if isinstance(lstart, list) else lstart
    t_stop = tuple(lstop) if isinstance(lstop, list) else lstop

    resultats = set()

    for m in mots:
        if not nmin <= len(m) <= nmax:
            continue

        if not m.startswith(t_start):
            continue
        if not m.endswith(t_stop):
            continue

        # 3. Vérification du milieu (lmid)
        condition_mid = False
        if isinstance(lmid, list):
            if any(sub in m for sub in lmid):
                condition_mid = True
        else:
            if lmid in m:
                condition_mid = True

        if condition_mid:
            resultats.add(m)

    return resultats


#### Fonction principale


def main() -> None:
    """
    Fonction principale pour tester les recherches sur le corpus.
    """
    try:
        ens = ensemble_mots(FILENAME)
    except FileNotFoundError:
        print("Erreur : Fichier introuvable.")
        return

    print("--- Exemples ---")
    print(f"Nombre total de mots : {len(ens)}")

    m7 = mots_de_n_lettres(ens, 7)
    mk = mots_avec(ens, 'k')
    intersect = m7 & mk
    print(f"Mots de 7 lettres contenant 'k' : {len(intersect)}")
    if intersect:
        print(f"Exemple : {random.choice(list(intersect))}")

    res_complexe = cherche2(ens, 'a', 'b', 'z', 16, 16)
    print(f"Test complexe (a...b...z, 16 lettres) : {res_complexe}")


if __name__ == "__main__":
    main()
