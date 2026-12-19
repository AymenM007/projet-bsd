"""Partie TP1 : chiffres classiques (Cesar, substitution, transposition), codes a la main."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def nettoyer(texte):
    """Garde uniquement les lettres A-Z, en majuscules (pas d'espaces ni d'accents)."""
    return "".join(c for c in texte.upper() if c in ALPHABET)


# --- Cesar : C = (M + k) mod 26 ---
def cesar_chiffrer(texte, k):
    return "".join(ALPHABET[(ALPHABET.index(c) + k) % 26] for c in nettoyer(texte))


def cesar_dechiffrer(texte, k):
    return cesar_chiffrer(texte, -k)


def cesar_force_brute(texte):
    """Teste les 25 cles. Retourne [(k, texte), ...]."""
    return [(k, cesar_dechiffrer(texte, k)) for k in range(1, 26)]


# --- Substitution : la cle est un alphabet de 26 lettres ---
def verifier_cle_substitution(cle):
    cle = nettoyer(cle)
    if len(cle) != 26 or set(cle) != set(ALPHABET):
        raise ValueError("la cle doit contenir les 26 lettres, chacune une seule fois")
    return cle


def substitution_chiffrer(texte, cle):
    cle = verifier_cle_substitution(cle)
    return "".join(cle[ALPHABET.index(c)] for c in nettoyer(texte))


def substitution_dechiffrer(texte, cle):
    cle = verifier_cle_substitution(cle)
    return "".join(ALPHABET[cle.index(c)] for c in nettoyer(texte))


# --- Transposition par colonnes ---
def ordre_colonnes(mot_cle):
    """Indices des colonnes dans l'ordre alphabetique du mot-cle
    (lettres repetees : de gauche a droite)."""
    return sorted(range(len(mot_cle)), key=lambda i: (mot_cle[i], i))


def transposition_chiffrer(texte, mot_cle):
    texte, mot_cle = nettoyer(texte), nettoyer(mot_cle)
    if not mot_cle:
        raise ValueError("mot-cle vide")
    n = len(mot_cle)
    texte += "X" * (-len(texte) % n)  # derniere ligne completee par des X
    lignes = [texte[i:i + n] for i in range(0, len(texte), n)]
    return "".join("".join(ligne[c] for ligne in lignes) for c in ordre_colonnes(mot_cle))


def transposition_dechiffrer(texte, mot_cle):
    texte, mot_cle = nettoyer(texte), nettoyer(mot_cle)
    if not mot_cle:
        raise ValueError("mot-cle vide")
    n = len(mot_cle)
    if len(texte) % n != 0:
        raise ValueError("la longueur du texte doit etre un multiple de celle du mot-cle")
    nb_lignes = len(texte) // n
    colonnes = {}
    debut = 0
    for c in ordre_colonnes(mot_cle):
        colonnes[c] = texte[debut:debut + nb_lignes]
        debut += nb_lignes
    return "".join(colonnes[c][i] for i in range(nb_lignes) for c in range(n))
