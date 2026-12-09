# CryptoBox : brique 3 (RSA jouet et SHA-256)

Outil en console, écrit en Python 3 (aucune dépendance à installer).

## Lancer l'outil

```
python main.py     # menu interactif
python tests.py    # vérifie tous les exemples du sujet
```

## Organisation

| Fichier | Rôle |
|---|---|
| `rsa_jouet.py` | Partie A : RSA codé à la main |
| `sha_tools.py` | Partie B : empreintes SHA-256 avec `hashlib` |
| `main.py` | Menu en console |
| `tests.py` | Tests avec les exemples du sujet |

## Partie A : comment c'est codé

- `fabriquer_cles(p, q, e)` calcule n = p × q et φ = (p − 1) × (q − 1), vérifie que n > 25, vérifie e puis cherche d.
- `verifier_e(e, phi)` teste tous les nombres de 2 à e : aucun ne doit diviser à la fois e et φ.
- `trouver_d(e, phi)` essaie d = 1, 2, 3… jusqu'à (e × d) mod φ = 1.
- `puissance_mod(m, e, n)` part de r = 1 et répète e fois r = (r × m) mod n. Il n'y a ni `pow` ni bibliothèque RSA.
- `chiffrer` et `dechiffrer` appellent `puissance_mod` avec e ou d.
- Les mots utilisent A = 0 … Z = 25, une lettre chiffrée seule = un nombre.
- `casser_rsa(n, e)` cherche le plus petit diviseur p de n, puis q = n / p, φ et d.

## Partie A : comment ça fonctionne

RSA repose sur le fait qu'il est facile de multiplier p et q, mais difficile de retrouver p et q à partir de n quand ils sont grands.
- Clé publique : (n, e). Clé privée : (n, d).
- On chiffre avec c = m^e mod n et on déchiffre avec m = c^d mod n.
- Cela marche car e × d ≡ 1 (mod φ).
- Ici n est minuscule : un simple essai de diviseurs casse la clé, ce qui est l'objet du « flag casse RSA ».
- Chiffrer lettre par lettre n'est pas sûr (une même lettre donne toujours le même nombre). Ce n'est qu'un jouet pédagogique.

## Partie B : comment c'est codé et comment ça fonctionne

- `hash_texte` encode le texte en UTF-8 et applique `hashlib.sha256`.
- `hash_fichier` lit le fichier par blocs de 64 Ko, ce qui fonctionne même pour un gros fichier.
- `comparer_fichiers` compare les deux empreintes : identiques ou modifiés.
- `retrouver_mot_de_passe` teste AAAA, AAAB… ZZZZ (26⁴ = 456 976 essais) jusqu'à trouver la même empreinte.
- SHA-256 est une fonction à sens unique : on ne peut pas remonter au texte, mais un petit mot de passe se retrouve en testant toutes les possibilités.

## Tests

`tests.py` vérifie : n = 55, φ = 40, d = 27 ; chiffrer 9 donne 14 ; `BSD` donne `1 2 27` ; n = 3233, d = 2753, chiffrer 65 donne 2790 ; les trois empreintes SHA-256 du sujet.

## Captures d'écran

(À ajouter : le menu, un chiffrement, un cassage RSA, une comparaison de fichiers.)
