"""Partie B : empreintes SHA-256 (bibliotheque standard hashlib)."""
import hashlib
import itertools
import string


def hash_texte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def hash_fichier(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(65536), b""):
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    """True si les deux fichiers sont identiques."""
    return hash_fichier(chemin1) == hash_fichier(chemin2)


def retrouver_mot_de_passe(empreinte, longueur=4):
    """Teste AAAA, AAAB... ZZZZ et garde celui qui a la meme empreinte."""
    empreinte = empreinte.strip().lower()
    for lettres in itertools.product(string.ascii_uppercase, repeat=longueur):
        mot = "".join(lettres)
        if hash_texte(mot) == empreinte:
            return mot
    return None
