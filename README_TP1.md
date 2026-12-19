# CryptoBox : TP 1 (chiffres classiques)

Outil en console, Python 3, aucune dependance. Tout est code a la main.

```
python main_tp1.py    # menu interactif
python tests_tp1.py   # verifie les exemples du sujet
```

| Fichier | Role |
|---|---|
| `classiques.py` | Cesar, substitution, transposition |
| `main_tp1.py` | Menu en console |
| `tests_tp1.py` | Tests avec les exemples du sujet |

Conventions : lettres majuscules A-Z, sans espaces ni accents (`nettoyer` filtre l'entree).
- Cesar : `C = (M + k) mod 26` ; `cesar_force_brute` teste les 25 cles.
- Substitution : la cle est un alphabet de 26 lettres (A -> 1re lettre de la cle, B -> 2e...), verifiee avant usage.
- Transposition : message ecrit en lignes sous le mot-cle (derniere ligne completee par des X), colonnes lues dans l'ordre alphabetique des lettres du mot-cle (lettres repetees : de gauche a droite).

Tests : `BONJOUR` -> `ERQMRXU` (k = 3) ; `ATTAQUE` -> `QZZQJXT` ; `RENDEZVOUSAMIDI` -> `ESIEVMRZANOIDUD` (mot-cle `PORTE`).
