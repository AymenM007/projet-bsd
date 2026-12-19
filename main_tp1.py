"""CryptoBox - TP 1 : chiffres classiques (menu en console)."""
import classiques as c


def menu_cesar():
    print("a) Chiffrer  b) Dechiffrer  c) Force brute")
    mode = input("> ").strip().lower()
    texte = input("Texte : ")
    if mode == "c":
        for k, essai in c.cesar_force_brute(texte):
            print(f"k = {k:2d} : {essai}")
    else:
        k = int(input("k = "))
        f = c.cesar_chiffrer if mode == "a" else c.cesar_dechiffrer
        print(f(texte, k))


def menu_cle(chiffrer, dechiffrer, invite_cle):
    print("a) Chiffrer  b) Dechiffrer")
    mode = input("> ").strip().lower()
    texte = input("Texte : ")
    cle = input(invite_cle)
    print((chiffrer if mode == "a" else dechiffrer)(texte, cle))


def main():
    while True:
        print("\n=== CryptoBox - TP1 ===\n1) Cesar   2) Substitution   3) Transposition   Q) Quitter")
        choix = input("> ").strip().upper()
        try:
            if choix == "1":
                menu_cesar()
            elif choix == "2":
                menu_cle(c.substitution_chiffrer, c.substitution_dechiffrer, "Cle (26 lettres) : ")
            elif choix == "3":
                menu_cle(c.transposition_chiffrer, c.transposition_dechiffrer, "Mot-cle : ")
            elif choix == "Q":
                break
        except ValueError as err:
            print("Erreur :", err)


if __name__ == "__main__":
    main()
