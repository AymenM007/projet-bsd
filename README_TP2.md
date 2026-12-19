# CryptoBox : TP 2 (Vigenere et casseur)

Outil en console, Python 3, aucune dependance. Tout est code a la main.

```
python main_tp2.py    # menu interactif
python tests_tp2.py   # verifie les exemples du sujet et le challenge
```

| Fichier | Role |
|---|---|
| `vigenere.py` | Partie A : Vigenere. Partie B : casseur |
| `main_tp2.py` | Menu en console |
| `tests_tp2.py` | Tests (exemples du sujet, casseur, challenge) |
| `sujet_casseur.txt`, `sujet_bonus.txt` | Textes chiffres du groupe 50 |

Dans le menu, on peut taper un texte ou donner le chemin d'un fichier (par exemple `sujet_casseur.txt`).

## Partie A : comment c'est code

- `normaliser` met en majuscules et retire les accents avec une table ecrite a la main.
- `_decaler(texte, cle, sens)` parcourt le texte : une lettre est decalee de la lettre de cle courante (A = 0 ... Z = 25), tout le reste (espaces, chiffres, ponctuation) est recopie tel quel.
- La cle n'avance que sur les lettres : le compteur `i` n'augmente que quand on traite une lettre.
- `vigenere_chiffrer` utilise sens = +1, `vigenere_dechiffrer` utilise sens = -1.

## Partie A : comment ca fonctionne

Vigenere est un Cesar dont le decalage change a chaque lettre, selon une cle qui se repete. Avec la cle `CLE`, les lettres sont decalees de 2, 11, 4, 2, 11, 4...

## Partie B : comment c'est code

- `lettres_seules` garde uniquement A-Z du texte chiffre.
- `decouper_colonnes(lettres, L)` fabrique L colonnes : `lettres[j::L]`.
- `lettre_la_plus_frequente` compte chaque lettre de la colonne et garde la plus frequente.
- `casser_vigenere(texte, L)` : pour chaque colonne, decalage = (lettre la plus frequente - E) mod 26, puis la lettre de cle de ce rang. On assemble les L lettres.
- Bonus : `essayer_longueurs` essaie L = 2 a 10, dechiffre, et note le texte (nombre de petits mots francais comme LE, DE, ET, QUE...). `longueur_probable` garde la plus petite longueur dont la note est proche (>= 70 %) du meilleur score.

## Partie B : comment ca fonctionne

Si la longueur L est bonne, chaque colonne a ete chiffree avec un seul decalage, c'est donc un simple Cesar. En francais la lettre la plus frequente est E : dans une colonne, la lettre la plus frequente est un E decale, ce qui donne le decalage. Il faut un texte assez long pour que E soit bien la plus frequente dans chaque colonne. Si L est mauvaise, les colonnes melangent plusieurs decalages et le texte dechiffre est illisible (score bas). Un multiple de la vraie longueur donne la meme cle repetee, d'ou le choix de la plus petite longueur.

## Resultats du challenge (groupe 50)

- Flag Vigenere (cle `NITJS`) : `MILDSYDT`
- Flag casseur (L = 6) : `PRHKJY`
- Bonus (longueur inconnue) : longueur 5, cle `OXOWW`

## Captures d'ecran

(A ajouter : le menu, un dechiffrement, le casseur, l'essai des longueurs 2 a 10.)
