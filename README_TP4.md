# CryptoBox : TP 4 (L'interro a fuite)

Outil en console, Python 3 + OpenCV (`pip install opencv-python`).

```
python main_tp4.py    # menu interactif
python tests_tp4.py   # verifie le dechiffrement et, si le dossier existe, l'enquete complete
```

Pour l'enquete : dezipper l'archive de la police dans un dossier `empreintes/` (une image `.png` par suspect, nommee avec sa cle), puis lancer `main_tp4.py`. Pour chaque option, le programme demande le fichier de la trace, l'echelle (1 si la trace a la taille des empreintes) et le dossier des empreintes.

## Menu

| Option | Action |
|---|---|
| 1 | Enquete complete : classement des suspects, coupable, message dechiffre, code a saisir (`INCONNU` si personne ne depasse le seuil). Le message se colle sur plusieurs lignes, puis une ligne vide valide la saisie ; une ligne vide seule utilise le message de la team 50. |
| 2 | Tableau des scores de tous les suspects, enregistre dans `tableau_scores.md` |
| 3 | Dechiffrer un message avec une cle donnee |
| 4 | Annoter l'empreinte du coupable : cree `vanille_annotee.png` avec la zone ou la trace a ete prise |
| Q | Quitter |

## Organisation

| Fichier | Role |
|---|---|
| `enquete.py` | Score trace/empreinte, recherche du coupable, dechiffrement, tableau, annotation |
| `main_tp4.py` | Menu en console |
| `tests_tp4.py` | Tests |
| `trace_team50.png` | La trace de la team 50 |
| `vanille_annotee.png` | Empreinte du coupable, avec la zone ou la trace a ete prise |
| `capture_tableau_scores.png` | Capture du tableau des scores dans le terminal |

## Comment c'est code

- `score_detaille(trace, empreinte)` reprend le programme de score du sujet : les deux images sont reduites de moitie, la trace est tournee de -60 a +60 degres (pas de 3), on garde le **centre** de la trace tournee et on le cherche dans l'empreinte avec `cv2.matchTemplate` (`TM_CCOEFF_NORMED`). Le score est le meilleur resultat. On garde aussi l'angle et la position pour annoter l'image.
- `charger_empreintes(dossier)` lit les images en niveaux de gris ; le nom du fichier est la cle de Vigenere.
- `comparer` calcule le score de la trace avec chaque suspect et trie du plus grand au plus petit.
- `trouver_coupable` renvoie le meilleur suspect seulement si son score depasse le seuil (0,60), sinon `None`.
- `vigenere_dechiffrer` decale chaque lettre avec la lettre de cle (la cle n'avance que sur les lettres, le reste est recopie) ; `extraire_code` prend le mot apres « LE CODE EST ».
- `enquete` enchaine tout. Sans coupable, la reponse est `INCONNU`.
- `tableau_markdown` fabrique le tableau des scores ; `annoter` dessine un rectangle rouge sur l'empreinte du coupable, la ou la trace a ete prise.
- Le parametre `echelle` (1 par defaut) permet de redimensionner la trace si elle n'a pas la meme taille que les empreintes.

## Comment ca fonctionne

Une trace est un morceau d'empreinte, tourne et abime. Pour retrouver a qui elle appartient, on cherche ou son centre ressemble le plus a chaque empreinte, pour tous les angles. Si c'est la bonne empreinte, le score est eleve ; sinon il reste bas. Le seuil du sujet est **0,60**. Le coupable est celui qui depasse le seuil, et sa cle (le nom de l'empreinte) dechiffre le message.

## Resultats : tableau de tous les scores (seuil utilise : 0,60)

Trace de la team 50 comparee aux 49 empreintes de la police :

| Rang | Suspect (cle) | Score | Verdict |
|---|---|---|---|
| 1 | VANILLE | 0.812 | COUPABLE |
| 2 | PIMENT | 0.438 | non |
| 3 | COTON | 0.433 | non |
| 4 | CUMIN | 0.367 | non |
| 5 | CANNELLE | 0.330 | non |
| 6 | MIMOSA | 0.323 | non |
| 7 | MYRTILLE | 0.320 | non |
| 8 | ORANGER | 0.306 | non |
| 9 | PEUPLIER | 0.304 | non |
| 10 | TILLEUL | 0.302 | non |
| 11 | POIVRIER | 0.300 | non |
| 12 | OLIVIER | 0.298 | non |
| 13 | NOISETTE | 0.295 | non |
| 14 | CYPRES | 0.283 | non |
| 15 | AMANDE | 0.276 | non |
| 16 | SEQUOIA | 0.273 | non |
| 17 | NOYER | 0.272 | non |
| 18 | SAFRAN | 0.270 | non |
| 19 | CHENE | 0.267 | non |
| 20 | HETRE | 0.261 | non |
| 21 | ERABLE | 0.259 | non |
| 22 | JASMIN | 0.253 | non |
| 23 | GLYCINE | 0.253 | non |
| 24 | EBENE | 0.251 | non |
| 25 | CORIANDRE | 0.238 | non |
| 26 | LAVANDE | 0.235 | non |
| 27 | CERISIER | 0.235 | non |
| 28 | FIGUIER | 0.234 | non |
| 29 | PECHER | 0.230 | non |
| 30 | SAPIN | 0.229 | non |
| 31 | BOULEAU | 0.227 | non |
| 32 | FUSAIN | 0.221 | non |
| 33 | CITRON | 0.220 | non |
| 34 | MUSCADE | 0.219 | non |
| 35 | ANIS | 0.216 | non |
| 36 | BAMBOU | 0.215 | non |
| 37 | ROMARIN | 0.213 | non |
| 38 | LILAS | 0.208 | non |
| 39 | FRAMBOISE | 0.205 | non |
| 40 | GINGEMBRE | 0.202 | non |
| 41 | MENTHE | 0.201 | non |
| 42 | PIVOINE | 0.198 | non |
| 43 | ACACIA | 0.197 | non |
| 44 | BASILIC | 0.193 | non |
| 45 | PLATANE | 0.189 | non |
| 46 | TULIPE | 0.187 | non |
| 47 | MELEZE | 0.187 | non |
| 48 | ORCHIDEE | 0.177 | non |
| 49 | TAMARIN | 0.175 | non |


Coupable : **VANILLE** (score 0.812). Message dechiffre :
`VOUS AVEZ MERITE UN POINT. LE SUJET, IL FAUDRA LE MERITER LE JOUR J. LE CODE EST LOUKOUM.`

**Code : `LOUKOUM`**

## Le piege rencontre

Le piege a eviter etait de se fier a une empreinte qui ressemble a la trace sans passer le seuil. Ici, un seul suspect depasse 0,60 : VANILLE (0,81), alors que le plus proche des autres, PIMENT, ne fait que 0,44. Il n'y a donc pas de faux jumeau qui prete a confusion, et ce n'est pas un faux doigt, puisque quelqu'un depasse le seuil. La verification finale est le dechiffrement : avec la cle VANILLE on obtient une vraie phrase francaise qui se termine par « LE CODE EST ... », alors qu'avec une mauvaise cle (par exemple CORIANDRE) le texte reste illisible.

## Bonus : empreinte annotee

La zone ou la trace a ete prise est entouree en rouge (c'est le centre de l'empreinte, la boucle) :

![empreinte du coupable annotee](vanille_annotee.png)

## Captures d'ecran

Tableau des scores affiche par le programme (menu, option 2). le tableau complet est ci-dessus.

![tableau des scores dans le terminal](capture_tableau_scores.png)
