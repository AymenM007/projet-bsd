"""TP 2 : Vigenere (chiffrement, dechiffrement) et casseur automatique, codes a la main."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Accents retires a la main (pas de bibliotheque)
ACCENTS = {
    "À": "A", "Â": "A", "Ä": "A", "Ç": "C", "É": "E", "È": "E", "Ê": "E", "Ë": "E",
    "Î": "I", "Ï": "I", "Ô": "O", "Ö": "O", "Ù": "U", "Û": "U", "Ü": "U", "Ÿ": "Y",
}


def normaliser(texte):
    """Majuscules, accents retires. Espaces, chiffres et ponctuation sont gardes."""
    resultat = ""
    for ch in texte.upper():
        resultat += ACCENTS.get(ch, ch)
    return resultat


def nettoyer_cle(cle):
    cle = "".join(c for c in normaliser(cle) if c in ALPHABET)
    if not cle:
        raise ValueError("la cle doit contenir au moins une lettre")
    return cle


def _decaler(texte, cle, sens):
    """sens = +1 pour chiffrer, -1 pour dechiffrer.
    La cle n'avance que sur les lettres (pas sur espaces, chiffres, ponctuation)."""
    cle = nettoyer_cle(cle)
    resultat = ""
    i = 0
    for ch in normaliser(texte):
        if ch in ALPHABET:
            decalage = ALPHABET.index(cle[i % len(cle)])
            resultat += ALPHABET[(ALPHABET.index(ch) + sens * decalage) % 26]
            i += 1
        else:
            resultat += ch
    return resultat


def vigenere_chiffrer(texte, cle):
    return _decaler(texte, cle, +1)


def vigenere_dechiffrer(texte, cle):
    return _decaler(texte, cle, -1)


# --- Casseur ---
def lettres_seules(texte):
    """Garde uniquement les lettres A-Z du texte chiffre."""
    return "".join(c for c in normaliser(texte) if c in ALPHABET)


def decouper_colonnes(lettres, longueur):
    """Colonne j : lettres j, j+L, j+2L..."""
    return [lettres[j::longueur] for j in range(longueur)]


def lettre_la_plus_frequente(colonne):
    """Lettre la plus frequente (a egalite : la premiere dans l'alphabet)."""
    meilleure, maxi = "A", -1
    for lettre in ALPHABET:
        n = colonne.count(lettre)
        if n > maxi:
            meilleure, maxi = lettre, n
    return meilleure


def casser_vigenere(texte, longueur):
    """Retrouve la cle de longueur L : dans chaque colonne, la lettre la plus
    frequente est un E chiffre. decalage = lettre - E (mod 26)."""
    if longueur < 1:
        raise ValueError("la longueur de la cle doit etre >= 1")
    colonnes = decouper_colonnes(lettres_seules(texte), longueur)
    cle = ""
    for colonne in colonnes:
        decalage = (ALPHABET.index(lettre_la_plus_frequente(colonne)) - ALPHABET.index("E")) % 26
        cle += ALPHABET[decalage]
    return cle


# --- Bonus : longueur de cle inconnue ---
MOTS_FRANCAIS = ["LE", "LA", "LES", "DE", "DES", "DU", "UN", "UNE", "ET", "EN", "QUE", "QUI",
                 "EST", "DANS", "POUR", "PAS", "SUR", "AU", "AUX", "SE", "CE", "IL", "NE"]


def score_francais(texte):
    """Nombre de petits mots francais frequents trouves dans le texte dechiffre."""
    mots = "".join(c if c in ALPHABET else " " for c in texte).split()
    return sum(1 for m in mots if m in MOTS_FRANCAIS)


def essayer_longueurs(texte, mini=2, maxi=10):
    """Pour chaque L : (L, cle, score, debut du texte dechiffre)."""
    resultats = []
    for L in range(mini, maxi + 1):
        cle = casser_vigenere(texte, L)
        clair = vigenere_dechiffrer(texte, cle)
        resultats.append((L, cle, score_francais(clair), clair[:60].replace("\n", " ")))
    return resultats


def longueur_probable(texte, mini=2, maxi=10):
    """Plus petite longueur dont le score est proche du meilleur (>= 70 %)."""
    resultats = essayer_longueurs(texte, mini, maxi)
    meilleur = max(r[2] for r in resultats)
    for r in resultats:
        if r[2] >= 0.7 * meilleur:
            return r[0], r[1]
