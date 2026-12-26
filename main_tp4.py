"""CryptoBox - TP 4 : enquete sur les empreintes (menu en console)."""
import os

import cv2

import enquete as q

MESSAGE_TEAM_50 = """QOHA LGIU MRZTEI PN CWTYX. GE FCUPX, DL
SIFOVV LR UPCMOEE TP USPR W. TP NSYE RAE
WSPKBCX."""


def lire_trace():
    chemin = input("Fichier de la trace : ").strip()
    trace = cv2.imread(chemin, 0)
    if trace is None:
        raise ValueError(f"impossible de lire l'image {chemin}")
    return trace


def lire_message():
    print("Message (colle-le, puis une ligne vide pour valider ; ligne vide seule = celui de la team 50) :")
    lignes = []
    while True:
        ligne = input()
        if not ligne.strip():
            break
        lignes.append(ligne)
    return "\n".join(lignes) if lignes else MESSAGE_TEAM_50


def lire_echelle():
    saisie = input("Echelle de la trace (Entree = 1) : ").strip()
    return float(saisie) if saisie else 1.0


def lire_dossier():
    dossier = input("Dossier des empreintes (Entree = empreintes) : ").strip() or "empreintes"
    if not os.path.isdir(dossier):
        raise ValueError(f"dossier introuvable : {dossier}")
    return q.charger_empreintes(dossier)


def main():
    while True:
        print("\n=== CryptoBox - TP4 ===")
        print("1) Enquete complete   2) Tableau des scores (README)   3) Dechiffrer avec une cle   4) Annoter l'empreinte du coupable   Q) Quitter")
        choix = input("> ").strip().upper()
        try:
            if choix == "1":
                trace, echelle, empreintes = lire_trace(), lire_echelle(), lire_dossier()
                message = lire_message()
                classement, coupable, phrase, code = q.enquete(trace, empreintes, message, echelle)
                for s, nom in classement[:5]:
                    print(f"  {nom:<12} {s:.3f}")
                print("Coupable :", coupable or "personne")
                if phrase:
                    print(phrase)
                print("Code a saisir :", code)
            elif choix == "2":
                trace, echelle, empreintes = lire_trace(), lire_echelle(), lire_dossier()
                tableau = q.tableau_markdown(q.comparer(trace, empreintes, echelle))
                print(tableau)
                with open("tableau_scores.md", "w", encoding="utf-8") as f:
                    f.write(tableau + "\n")
                print("\n(tableau enregistre dans tableau_scores.md, a coller dans le README)")
            elif choix == "3":
                print(q.vigenere_dechiffrer(input("Message : "), input("Cle : ").strip().upper()))
            elif choix == "4":
                trace, echelle, empreintes = lire_trace(), lire_echelle(), lire_dossier()
                classement = q.comparer(trace, empreintes, echelle)
                coupable = q.trouver_coupable(classement)
                if coupable is None:
                    print("Aucun coupable : rien a annoter.")
                else:
                    s, angle = q.annoter(empreintes[coupable], trace, echelle, "vanille_annotee.png")
                    print(f"Coupable : {coupable} (score {s:.3f}, angle {angle}).")
                    print("Image enregistree : vanille_annotee.png")
            elif choix == "Q":
                break
        except (ValueError, OSError) as err:
            print("Erreur :", err)


if __name__ == "__main__":
    main()
