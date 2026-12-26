import os

import cv2

import enquete as q

MESSAGE = """QOHA LGIU MRZTEI PN CWTYX. GE FCUPX, DL
SIFOVV LR UPCMOEE TP USPR W. TP NSYE RAE
WSPKBCX."""

# Dechiffrement avec la cle du coupable
phrase = q.vigenere_dechiffrer(MESSAGE, "VANILLE")
assert " ".join(phrase.split()).endswith("LE CODE EST LOUKOUM.")
assert q.extraire_code(phrase) == "LOUKOUM"
assert q.extraire_code("RIEN ICI") is None
# une mauvaise cle ne donne pas de phrase lisible
assert q.extraire_code(q.vigenere_dechiffrer(MESSAGE, "CORIANDRE")) is None

# Cas du faux doigt : aucun score au-dessus du seuil -> INCONNU
assert q.trouver_coupable([(0.41, "CUMIN"), (0.30, "PIMENT")]) is None
assert q.trouver_coupable([(0.81, "VANILLE"), (0.41, "CUMIN")]) == "VANILLE"

# Comparaison d'images (si le dossier d'empreintes est present)
if os.path.isdir("empreintes"):
    trace = cv2.imread("trace_team50.png", 0)
    empreintes = q.charger_empreintes("empreintes")
    # echelle 1 pour la vraie trace ; 1.18 si le fichier est une capture d'ecran reduite
    for echelle in (1.0, 1.18):
        classement, coupable, phrase, code = q.enquete(trace, empreintes, MESSAGE, echelle=echelle)
        if coupable == "VANILLE":
            break
    assert coupable == "VANILLE" and classement[0][0] > q.SEUIL > classement[1][0]
    assert code == "LOUKOUM"
    print("Enquete complete : OK")
else:
    print("(dossier 'empreintes' absent : tests d'images ignores)")

print("Tous les tests du TP4 passent.")
