"""CryptoBox - TP 3 : RSA jouet et empreintes SHA-256 (menu en console)."""
import rsa_jouet as r
import sha_tools as s


def lire_nombres(invite):
    return [int(x) for x in input(invite).split()]


def menu_rsa():
    print("\n1) Fabriquer des cles  2) Chiffrer un mot  3) Dechiffrer  4) Casser RSA")
    choix = input("> ")
    if choix == "1":
        p, q, e = (int(input(f"{nom} = ")) for nom in ("p", "q", "e"))
        n, phi, d = r.fabriquer_cles(p, q, e)
        print(f"n = {n}, phi = {phi}, d = {d}")
    elif choix == "2":
        mot = input("Mot : ")
        n, e = int(input("n = ")), int(input("e = "))
        print(*r.chiffrer_mot(mot, e, n))
    elif choix == "3":
        nombres = lire_nombres("Nombres (separes par des espaces) : ")
        n, d = int(input("n = ")), int(input("d = "))
        print(r.dechiffrer_mot(nombres, d, n))
    elif choix == "4":
        n, e = int(input("n = ")), int(input("e = "))
        p, q, phi, d = r.casser_rsa(n, e)
        print(f"p = {p}, q = {q}, phi = {phi}, d = {d}")
        nombres = lire_nombres("Message chiffre : ")
        print("Message :", r.dechiffrer_mot(nombres, d, n))


def menu_sha():
    print("\n1) Hash d'un texte  2) Hash d'un fichier  3) Comparer 2 fichiers  4) Retrouver un mot de passe")
    choix = input("> ")
    if choix == "1":
        print(s.hash_texte(input("Texte : ")))
    elif choix == "2":
        print(s.hash_fichier(input("Fichier : ")))
    elif choix == "3":
        a, b = input("Fichier 1 : "), input("Fichier 2 : ")
        print("Identiques" if s.comparer_fichiers(a, b) else "Modifies")
    elif choix == "4":
        mot = s.retrouver_mot_de_passe(input("Empreinte : "))
        print("Mot de passe :", mot if mot else "introuvable")


def main():
    while True:
        print("\n=== CryptoBox ===\nA) RSA jouet   B) SHA-256   Q) Quitter")
        choix = input("> ").strip().upper()
        try:
            if choix == "A":
                menu_rsa()
            elif choix == "B":
                menu_sha()
            elif choix == "Q":
                break
        except (ValueError, OSError) as err:
            print("Erreur :", err)


if __name__ == "__main__":
    main()
