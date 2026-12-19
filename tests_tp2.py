import vigenere as v

# Exemples du sujet
assert v.vigenere_chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
assert v.vigenere_chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"
assert v.vigenere_dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
assert v.vigenere_dechiffrer("EP VAX, 14W", "TP") == "LA CLE, 14H"
assert v.vigenere_chiffrer("Clé à l'école", "CLE") == v.vigenere_chiffrer("CLE A L'ECOLE", "CLE")

# Casseur sur un texte francais fait pour le test
TEXTE = (
    "LE JARDIN DE MA GRAND-MERE ETAIT UN ENDROIT TRES CALME OU LES ENFANTS "
    "VENAIENT JOUER APRES L'ECOLE. ELLE Y PLANTAIT DES LEGUMES, DES FLEURS ET "
    "QUELQUES ARBRES FRUITIERS QUE LE VOISIN VENAIT PARFOIS ADMIRER. CHAQUE "
    "ETE, NOUS RECOLTIONS LES TOMATES ET LES HARICOTS DE LA SEMAINE, PUIS NOUS "
    "LES PARTAGIONS AVEC TOUTE LA FAMILLE REUNIE DANS LA GRANDE CUISINE. "
    "LE SOIR, ELLE RACONTAIT DES HISTOIRES DE SON ENFANCE, DE LA MER ET DES "
    "VOYAGES QU'ELLE AVAIT FAITS AVEC SES PARENTS. NOUS L'ECOUTIONS SANS "
    "NOUS LASSER, ASSIS SOUS LA VIEILLE LAMPE DE LA TERRASSE, ENTENDANT AU "
    "LOIN LE BRUIT DES VOITURES QUI PASSAIENT SUR LA ROUTE DE LA VALLEE. "
) * 3
assert v.casser_vigenere(v.vigenere_chiffrer(TEXTE, "CLE"), 3) == "CLE"
assert v.casser_vigenere(v.vigenere_chiffrer(TEXTE, "SOLEIL"), 6) == "SOLEIL"

# Challenge du groupe 50
assert v.vigenere_dechiffrer("ZQEMKLLM", "NITJS") == "MILDSYDT"
with open("sujet_casseur.txt", encoding="utf-8") as f:
    assert v.casser_vigenere(f.read(), 6) == "PRHKJY"
with open("sujet_bonus.txt", encoding="utf-8") as f:
    assert v.longueur_probable(f.read()) == (5, "OXOWW")

print("Tous les tests du TP2 passent.")
