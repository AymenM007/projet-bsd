"""CryptoBox - TP 2 : Vigenere et casseur (menu en console)."""
import os

import vigenere as v


def lire_texte(invite):
    """Saisie d'un texte, ou d'un chemin de fichier s'il existe."""
    saisie = input(invite)
    if os.path.isfile(saisie.strip()):
        with open(saisie.strip(), encoding="utf-8") as f:
            return f.read()
    return saisie


def main():
    while True:
        print("\n=== CryptoBox - TP2 ===")
        print("1) Chiffrer   2) Dechiffrer   3) Casser (longueur connue)   4) Casser (longueur inconnue)   Q) Quitter")
        choix = input("> ").strip().upper()
        try:
            if choix == "1":
                print(v.vigenere_chiffrer(lire_texte("Texte : "), input("Cle : ")))
            elif choix == "2":
                print(v.vigenere_dechiffrer(lire_texte("Texte : "), input("Cle : ")))
            elif choix == "3":
                texte = lire_texte("Texte chiffre (ou fichier) : ")
                cle = v.casser_vigenere(texte, int(input("Longueur de la cle : ")))
                print("Cle trouvee :", cle)
                print(v.vigenere_dechiffrer(texte, cle)[:300])
            elif choix == "4":
                texte = lire_texte("Texte chiffre (ou fichier) : ")
                for L, cle, score, debut in v.essayer_longueurs(texte):
                    print(f"L = {L:2d} | cle = {cle:<10} | score = {score:3d} | {debut}")
                L, cle = v.longueur_probable(texte)
                print(f"Longueur probable : {L}, cle : {cle}")
            elif choix == "Q":
                break
        except (ValueError, OSError) as err:
            print("Erreur :", err)


if __name__ == "__main__":
    main()
