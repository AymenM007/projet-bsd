"""TP 4 : l'interro a fuite. Comparer une trace a des empreintes, puis dechiffrer le message (Vigenere)."""
import glob
import os

import cv2

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SEUIL = 0.60  # au-dessus : c'est le coupable


# ---------- Partie 1 : comparer la trace avec une empreinte ----------
def score_detaille(trace, empreinte, echelle=1.0):
    """Programme de score du sujet. On compare le CENTRE de la trace tournee
    (de -60 a +60 degres, par pas de 3) avec toute l'empreinte.
    Retourne (meilleur score, angle, (x, y, largeur, hauteur) dans l'empreinte en pleine taille).
    echelle : permet d'agrandir/reduire la trace si elle n'a pas la meme taille que les empreintes."""
    if echelle != 1.0:
        trace = cv2.resize(trace, None, fx=echelle, fy=echelle, interpolation=cv2.INTER_CUBIC)
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur, meilleur_angle, meilleure_pos = -1, 0, (0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, maxi, _, pos = cv2.minMaxLoc(res)
        if maxi > meilleur:
            meilleur, meilleur_angle, meilleure_pos = maxi, angle, pos
    ch, cw = centre.shape
    zone = (meilleure_pos[0] * 2, meilleure_pos[1] * 2, cw * 2, ch * 2)
    return float(meilleur), meilleur_angle, zone


def score(trace, empreinte, echelle=1.0):
    return score_detaille(trace, empreinte, echelle)[0]


def charger_empreintes(dossier):
    """Charge toutes les images d'un dossier en niveaux de gris : {nom: image}.
    Le nom du fichier (sans extension) est la cle de Vigenere."""
    empreintes = {}
    for chemin in sorted(glob.glob(os.path.join(dossier, "*.png"))):
        nom = os.path.splitext(os.path.basename(chemin))[0].upper()
        image = cv2.imread(chemin, 0)
        if image is not None:
            empreintes[nom] = image
    if not empreintes:
        raise ValueError(f"aucune empreinte .png dans {dossier}")
    return empreintes


def comparer(trace, empreintes, echelle=1.0):
    """Retourne la liste [(score, nom)] triee du plus grand au plus petit."""
    return sorted(((score(trace, e, echelle), nom) for nom, e in empreintes.items()), reverse=True)


def trouver_coupable(classement, seuil=SEUIL):
    """Nom du coupable si le meilleur score depasse le seuil, sinon None (faux doigt)."""
    meilleur, nom = classement[0]
    return nom if meilleur > seuil else None


# ---------- Partie 2 : dechiffrer le message avec la cle du coupable ----------
def vigenere_dechiffrer(texte, cle):
    """Les non-lettres (espaces, points, retours a la ligne) sont recopiees ; la cle n'avance que sur les lettres."""
    resultat, i = "", 0
    for ch in texte.upper():
        if ch in ALPHABET:
            resultat += ALPHABET[(ALPHABET.index(ch) - ALPHABET.index(cle[i % len(cle)])) % 26]
            i += 1
        else:
            resultat += ch
    return resultat


def extraire_code(phrase):
    """Le code est le mot apres 'LE CODE EST' (sans le point final)."""
    marque = "LE CODE EST"
    phrase = " ".join(phrase.upper().split())
    if marque not in phrase:
        return None
    return "".join(c for c in phrase.split(marque)[1] if c in ALPHABET)


def enquete(trace, empreintes, message, echelle=1.0, seuil=SEUIL):
    """Enquete complete. Retourne (classement, coupable, phrase, code).
    Sans coupable : code = 'INCONNU'."""
    classement = comparer(trace, empreintes, echelle)
    coupable = trouver_coupable(classement, seuil)
    if coupable is None:
        return classement, None, None, "INCONNU"
    phrase = vigenere_dechiffrer(message, coupable)
    return classement, coupable, phrase, extraire_code(phrase) or "INCONNU"


# ---------- Outils pour le README ----------
def tableau_markdown(classement, seuil=SEUIL):
    lignes = ["| Rang | Suspect (cle) | Score | Verdict |", "|---|---|---|---|"]
    for rang, (s, nom) in enumerate(classement, 1):
        lignes.append(f"| {rang} | {nom} | {s:.3f} | {'COUPABLE' if s > seuil else 'non'} |")
    return "\n".join(lignes)


def annoter(empreinte, trace, echelle, chemin_sortie):
    """Dessine un rectangle rouge la ou la trace a ete prise sur l'empreinte du coupable."""
    s, angle, (x, y, w, h) = score_detaille(trace, empreinte, echelle)
    image = cv2.cvtColor(empreinte, cv2.COLOR_GRAY2BGR)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 255), 3)
    cv2.putText(image, f"trace (angle {angle}, score {s:.2f})", (10, 28),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
    cv2.imwrite(chemin_sortie, image)
    return s, angle
