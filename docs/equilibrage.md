# Équilibrage (lot 1)

Toutes les valeurs sont dans `src/jeu.rs`. Méthode « tableur d'abord » (skill game-feel-balancing) : formules simples, puis simulation d'un joueur glouton pour vérifier les paliers (`aquarium --simulation`, 3 parties de 120 h de jeu).

## Revenu d'un poisson

`revenu/s = base(rareté) × taille × 1,2^(niveau − 1)`

| Rareté | Base /s | Couleur |
|---|---|---|
| Commun | 1 | gris #b4bcc4 |
| Peu commun | 4 | vert #6cd86a |
| Rare | 16 | bleu #4ca0ff |
| Épique | 70 | violet #b86cff |
| Légendaire | 320 | or #ffc845 |
| Mythique | 1 500 | rouge #ff526e |
| Préhistorique (lot 3 ; v0.22 : entre Mythique et Céleste) | 3 400 (220 000 avant la v0.22) | ambre #e89a3a + sédiments qui coulent |
| Futuriste (v0.22, entre Préhistorique et Céleste) | 5 000 | cyan électrique #2ec4ff + anneau cyan/magenta, balayage, étincelles |
| Céleste | 7 500 | turquoise #72f2e6 |
| Irréel | 40 000 | rose + arc-en-ciel animé |

Rapport ≈ ×4,5 par rareté (exponentielle douce). Taille : 0,6 à 1,5, tirée `0,6 + 0,9·u^1,5` (les petits sont plus fréquents, moyenne ≈ 0,96).

## Œufs

`prix = prix de base × (1 + n/10)²`, n = œufs de ce type déjà ouverts (polynomial : chaque œuf monte, sans mur exponentiel pour la chasse aux raretés hautes).

| Œuf | Prix de base | Commun | Peu c. | Rare | Épique | Légend. | Mythique | Céleste | Irréel | Préhist. |
|---|---|---|---|---|---|---|---|---|---|---|
| Rivière | 80 | 70 | 25 | 4,5 | 0,5 | | | | | |
| Lagon | 5 000 | 30 | 42 | 20 | 6,5 | 1,5 | | | | |
| Abysses | 1 000 000 | | 20 | 42 | 26 | 9,5 | 2,5 | | | |
| Cosmique | 500 000 000 | | | 22 | 36 | 26 | 11 | 4,5 | 0,5 | |
| Ambre (lot 3) | 30 000 000 000 | | | | | | | 12 | 8 | 80 |

Tables vérifiées par test (200 000 tirages par œuf, écart < 0,35 point).

## Niveaux (« Nourrir »)

`coût(n → n+1) = base × taille × 120 × 1,9^(n − 1)`, niveau max 10 (×5,16).
Rentabilité d'un niveau = 600 s au niveau 1, ≈ 6 h 30 au niveau 9 : puits d'argent de long terme, l'œuf suivant reste le meilleur choix la plupart du temps.

## Autres règles

- Départ : un Commun de taille 1 offert → premier œuf (80) en **1 min 20 s**.
- Aquarium : 40 poissons qui nagent et rapportent ; au-delà, réserve (ne rapporte pas). Le réglage « Poissons dessinés » ne change que l'affichage.
- Relâcher : rend 20 s du revenu du poisson (jamais rentable de relâcher un œuf frais, sauf un Rare d'une rivière, voulu).
- Hors ligne : revenu × durée depuis la dernière sauvegarde, plafond 8 h, message « Pendant ton absence : +X ».
- Argent plafonné à 1e300 (le JSON n'accepte pas l'infini). Affichage : 742 · 1,23 k · 45,6 M · 1,2 Md · Bn · Bd · Tn · Td · Qn · Qd, puis 1,23e30.

## Simulation (joueur glouton, temps de fond d'écran allumé)

| Jalon | Partie 1 | Partie 2 | Partie 3 |
|---|---|---|---|
| 1er œuf de rivière | 1 min 20 | 1 min 20 | 1 min 20 |
| 1er œuf de lagon | 9 min | 9 min | 11 min |
| 1 k/s | 1 h 24 | 38 min | 1 h 14 |
| 1er œuf des abysses | 2 h 47 | 2 h 11 | 2 h 36 |
| 10 k/s | 11 h 28 | 6 h 57 | 7 h 50 |
| 1er œuf cosmique | 27 h | 22 h 52 | 21 h 53 |
| 1er Céleste | — | 37 h | — |
| Revenu après 120 h | 49 k/s | 202 k/s | 94 k/s |

Lecture : au rythme d'un PC allumé ~8 h par jour (+ 8 h hors ligne la nuit), les abysses arrivent le 1er jour, le cosmique vers le 2e-3e jour, Céleste et Irréel restent des chasses sur la semaine et au-delà. Un vrai joueur, moins optimal, sera plus lent : à revoir avec ses retours (leviers : prix des œufs, `revenu_base`, pente du prix `n/10`).

## Espèces (lot 2)

L'espèce et la variante d'un poisson sont tirées de sa graine (`especes::choisir`), après la rareté : le flux aléatoire des œufs est le même qu'au lot 1, donc toutes les courbes ci-dessus restent valables. Le revenu ne dépend pas de l'espèce (pas de bonus de taille). Dans une rareté, chaque espèce a le poids 1, sauf Jörmungandr (0,35).

Affichage : la limite `max_affiches` (40) compte des places : créature énorme = 2, colossale = 4, deux colossales au plus. Tous les poissons de l'aquarium (40 au plus) rapportent, affichés ou non.

## Lot 3 : rareté Préhistorique et œuf d'ambre

- 9e rareté au-dessus d'Irréel : revenu de base 220 000/s (×5,5, le même pas que les autres). Ses 10 espèces (mégalodon, mosasaure, liopleurodon, ichthyosaure, dunkleosteus, hélicoprion, anomalocaris, ammonite, basilosaurus, trilobite) ne sortent que de l'œuf d'ambre.
- Œuf d'ambre : 30 Md (3e10), 80 % Préhistorique, 12 % Céleste, 8 % Irréel. Gain moyen ≈ 180 k/s par œuf : un peu moins rentable que le cosmique neuf, beaucoup plus que le cosmique déjà ouvert des centaines de fois → objectif de fin de partie.
- Sauvegardes : `oeufs_ouverts` et `eclos` sont des listes complétées par `migrer` (version 3) ; une sauvegarde v1/v2 se charge sans perte (test `sauvegarde_lot1_migree_sans_perte`).
- Simulation (600 h = 25 jours de fond d'écran, le joueur glouton n'économise pas plus d'un jour pour un œuf) : partie 1 et 3 plafonnent à 150-190 k/s sans atteindre l'ambre en 25 jours ; partie 2 ouvre le 1er œuf d'ambre à 11 j 6 h, passe à 1 M/s dans l'heure et finit à 39 M/s. L'ambre est donc une chasse de 2 à 4 semaines ; levier si trop long : son prix.

## v0.8 : shiny, modificateurs et index

Tirés à l'éclosion à partir de la graine du poisson (`Forme::tirer`, flux à part : le tirage des raretés et des espèces ne change pas). Shiny et modificateur sont indépendants (un poisson peut être shiny ET Galaxie : ×60). Au plus un modificateur. Le poisson offert au départ est toujours normal.

| Forme | Chance | Revenu | Effet |
|---|---|---|---|
| Shiny | 1/100 | ×5 | vraie recoloration (teinte dominante tournée de 0,36 à 0,7 tour selon l'espèce, gris teintés), traînée d'étincelles, étoiles, révélation fêtée |
| Doré | 1/20 | ×1,5 | rampe dorée à 40 %, reflet qui glisse, anneau doré à éclats |
| Diamant | 1/60 | ×2,5 | blanc bleuté à facettes, facettes qui s'allument sur l'anneau |
| Électrique | 1/120 | ×3 | couleurs vives un peu froides, anneau qui grésille, arcs brefs |
| Arc-en-ciel | 1/150 | ×4 | bandes de teinte qui tournent (palette tournée, pas chaque pixel) |
| Ombre | 1/250 | ×5 | plus sombre, violacée, +12 % (agrandie au plus proche, jamais réduite), fumée |
| Cristal | 1/400 | ×7 | pâle, translucide, facettes |
| Galaxie | 1/1000 | ×12 | ciel de nuit, étoiles qui clignent |

Espérance d'un poisson éclos : modificateurs ×1,129 (+12,9 %), shiny ×1,04, ensemble **×1,174** (`Forme::esperance`, testé). Le joueur glouton de la simulation compte cette espérance dans le gain d'un œuf ; « Équiper les meilleurs » et « Auto » suivent le revenu réel (forme comprise, test `equiper_les_meilleurs_avec_formes`). Le coût de « Nourrir » suit aussi la forme : un niveau se rentabilise pareil (600 s au niveau 1), shiny ou non.

**Index** (onglet Index de l'Écloserie) : Normal (espèce éclose sous n'importe quelle forme), un par modificateur, Shiny ; 9 index de 61 espèces. Chaque index complet donne **+5 % de tout le revenu, pour toujours** (`BONUS_INDEX`, multiplicatif sur le revenu de l'aquarium, gains hors ligne compris ; 9 index = +45 %). Les anciennes sauvegardes (v1-v3) chargent tous leurs poissons normaux, et chaque espèce déjà vue compte dans l'index Normal (test `sauvegarde_v3_migree_en_normal`).

Tirages vérifiés par test (2 millions : écart < 5 écarts-types par modificateur, shiny × Doré indépendants).

Simulation (600 h = 25 jours de fond d'écran, mêmes règles que le lot 3) :

| Jalon | Partie 1 | Partie 2 | Partie 3 |
|---|---|---|---|
| 1 k/s | 1 h 39 | 27 min | 2 h 05 |
| 1er œuf des abysses | 2 h 53 | 2 h 05 | 3 h 14 |
| 10 k/s | 10 h 03 | 7 h 43 | 7 h 05 |
| 1er œuf cosmique | 1 j 1 h | 1 j 4 h | 21 h 47 |
| 1er œuf d'ambre | — | 19 j 3 h | — |
| Fin (25 j) | 100 k/s | 41,1 M/s | 159 k/s |
| Shiny / modifiés dans l'aquarium | 2 / 7 | 1 / 6 | 0 / 7 |
| Index Normal | 35/61 | 51/61 | 36/61 |

Lecture : les premières heures bougent peu (l'espérance ne vaut que +17 %, et un modifié est rare au début) ; un shiny ou un Diamant tôt dans la partie se sent (×2,5 à ×5 sur un poisson). Aucun index n'est complet en 25 jours : l'index Normal (dernières espèces Préhistoriques et Irréelles) est l'objectif du mois, les index de modificateurs et Shiny sont des chasses de très long terme (environ 700 œufs ouverts en 25 jours → ~7 shiny et ~35 Dorés pour 61 espèces). Leviers si c'est trop lent : `CHANCE_SHINY`, chances des modificateurs, ou un index Normal par rareté.

## Œufs exceptionnels (v0.10)

Disponibles par moments (heure UTC, jamais deux à la fois ; test `oeufs_exceptionnels`). Le joueur glouton de `--simulation` les ignore (il n'attend pas) : la progression de base ne dépend pas d'eux.

| Œuf | Quand (UTC) | Prix de base | Commun | Peu c. | Rare | Épique | Légend. | Mythique | Céleste | Irréel | Préhist. | Shiny | Modif. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Doré | 0-2 h, 8-10 h, 16-18 h | 250 000 | 10 | 30 | 32 | 18 | 8 | 2 | | | | ×5 (5 %) | ×4 (≈ 36 %) |
| Arc-en-ciel | 4-6 h, 12-14 h, 20-22 h | 50 000 000 | | 10 | 30 | 32 | 18 | 8 | 2 | | | ×2 | ×8 (≈ 71 %) |
| Éclipse | 21-22 h (heure locale) | 5 000 000 000 | | | | 10 | 30 | 30 | 20 | 8 | 2 | ×10 (10 %) | ×3 |

Prix : même règle `base × (1 + n/10)²`. Placés entre les œufs ordinaires (Doré entre Lagon et Abysses, Arc-en-ciel entre Abysses et Cosmique, Éclipse entre Cosmique et Ambre) : une bonne affaire quand on tombe dessus, jamais obligatoire.

## Œuf doré par hasard (v0.10)

Chaque œuf ordinaire acheté a 3 % de chances (`CHANCE_OEUF_DORE`) de devenir doré : rareté = la meilleure de deux tirages, shiny ×3, modificateurs ×2, éclosion dorée. Effet mesuré (test `oeuf_dore_par_hasard`, 40 000 œufs de rivière) : Rare ou mieux ≈ ×1,9. Espérance de revenu d'un œuf : +≈ 4 % (sans effet visible sur les jalons de la simulation).

## Pitié (v0.11)

Malchance limitée, par œuf : un compteur (`Partie.pitie`, sauvegarde v6) compte les œufs de ce type ouverts de suite SANS la rareté garantie ; le N-ième la donne d'office (tirage limité aux raretés garanties de l'œuf, mêmes proportions entre elles : test `pitie_respecte_les_proportions`), puis le compteur repart à zéro (aussi quand la rareté sort d'elle-même). La carte de l'œuf affiche « Épique ou mieux garanti dans 12 œufs » ; l'éclosion forcée porte la plaque GARANTI !. Le seuil vise la rareté « notable » de chaque œuf (Épique ou mieux pour les premiers, plus haut quand Épique est déjà courant) ; l'œuf d'ambre n'en a pas (80 % de Préhistorique).

| Œuf | Garanti | Chance normale | N | Taux réel avec pitié | Séries qui vont au bout |
|---|---|---|---|---|---|
| Rivière | Épique+ | 0,5 % | 40 | 2,75 % | 82 % |
| Lagon | Épique+ | 8 % | 25 | 9,1 % | 13,5 % |
| Abysses | Légendaire+ | 12 % | 25 | 12,5 % | 4,7 % |
| Cosmique | Mythique+ | 16 % | 25 | 16,2 % | 1,5 % |
| Ambre | — | | | | |
| Doré | Légendaire+ | 10 % | 20 | 11,4 % | 13,5 % |
| Arc-en-ciel | Mythique+ | 10 % | 20 | 11,4 % | 13,5 % |
| Éclipse | Irréel (v0.22 : Préhistorique n'en fait plus partie) | 8 % | 20 | 9,9 % | 20,5 % |
| Aurore (v0.22) | Irréel | 20 % | 20 | 20,2 % | 1,4 % |
| Chromé (v0.22) | Céleste+ | 11 % | 15 | 13,3 % | 17,4 % |

(Taux réel = 1 / durée moyenne d'une série = p / (1 − (1 − p)^N).) La rivière est volontairement généreuse : l'Épique du 40e œuf (≈ 2 000 de prix) est la première vraie surprise de la partie. Ailleurs la pitié ne change presque rien en moyenne, elle coupe seulement les très mauvaises séries.

Ouvertures ×3 / ×10 : prix = somme des prix successifs (`Partie::prix_lot`, même pente `(1 + n/10)²`), tout ou rien ; chaque œuf du lot est tiré exactement comme un œuf seul (doré par hasard, pitié comprise). Ouverture auto : relance le même lot 1 s après chaque révélation, s'arrête sur la rareté choisie ou mieux (Légendaire par défaut), sur un shiny (case cochée par défaut) ou quand l'argent manque. Tout se paie avec l'argent du jeu.

Simulation (600 h, mêmes 3 parties ; le flux aléatoire change dès qu'une pitié tombe) :

| Jalon | v0.10 (1 / 2 / 3) | v0.11 (1 / 2 / 3) |
|---|---|---|
| 1 k/s | 1 h 15 / 34 min / 1 h 31 | 38 min / 24 min / 1 h 15 |
| 10 k/s | 6 h 54 / 10 h 02 / 10 h 39 | 7 h 00 / 5 h 31 / 8 h 01 |
| 1er œuf cosmique | 1 j 2 h / 23 h 53 / 1 j 6 h | 1 j 3 h / 18 h 34 / 23 h 35 |
| 1er œuf d'ambre | 7 j 17 h / 8 j 1 h / 12 j 14 h | 12 j 9 h / 13 j 19 h / 16 j 2 h |
| Fin (25 j) | 39,2 / 50,9 / 47 M/s | 47,1 / 54 / 59,8 M/s |

Lecture : la pitié de la rivière accélère la première heure (un Épique arrive tôt), le reste de la courbe bouge dans le bruit des tirages ; revenu final +10 à +25 %. Levier si c'est trop généreux : le N de la rivière (40 → 60).

## v0.16 : nourriture

Sept nourritures achetées dans l'Écloserie (onglet Nourriture, réserve de 999 au plus), jetées dans l'aquarium ; les poissons qui les mangent donnent un bonus temporaire. Valeurs dans `src/nourriture.rs`.

| Nourriture | Prix | Revenu | Durée d'un repas | Chance éclosions | Morceaux × bouchées | Poissons attirés | Revenu « rentable » |
|---|---|---|---|---|---|---|---|
| Flocons | 15 | ×1,5 | 1 min | | 6 × 1 | minuscules à moyens | ≈ 0,5/s |
| Granulés | 1 500 | ×1,75 | 1 min 30 | | 4 × 1 | petits à grands | ≈ 20/s |
| Vers de vase | 60 k | ×2 | 2 min | | 3 × 1 | petits à grands | ≈ 500/s |
| Crevette | 2,5 M | ×2,5 | 2 min 30 | | 1 × 2 | moyens à énormes | ≈ 10 k/s |
| Morceau de calamar | 50 M | ×3 | 3 min | ×1,5 | 1 × 3 | moyens à énormes | ≈ 140 k/s |
| Cage à requins | 1,5 Md | ×4 | 4 min | ×2 | 1 × 4 | grands à colossaux | ≈ 2 M/s |
| Festin abyssal | 50 Md | ×6 | 5 min | ×3 | 1 × 5 | tous | ≈ 30 M/s |

- Prix ≈ revenu rentable × (mult − 1) × durée : une nourriture se rembourse dès que le revenu dépasse cette valeur. Tenir un bonus en continu coûte prix / durée par seconde (cage : 6,25 M/s) : chaque palier devient le bon choix quand le revenu grandit (calamar vers 1 M/s, cage vers 10 M/s, festin vers 40 M/s).
- Un seul bonus à la fois (`nourriture::ajouter`) : la valeur (mult − 1) × secondes se conserve. Meilleure nourriture : elle remplace, le reste de l'ancienne converti ; moins bonne : prolonge à proportion (60 s de flocons = 30 s de vers). Chaque repas s'ajoute au temps restant (v0.19 : plus de plafond de 3 repas ; garde-fou 30 jours). Pas de multiplicateurs empilés.
- Chaque bouchée donne sa part du repas (1 / (morceaux × bouchées)) : il faut que les poissons mangent tout. Un morceau resté 25 s sur le sable disparaît.
- Le bonus s'use en temps réel, compte aussi hors ligne pour le temps qui lui restait ; la chance multiplie les bonus shiny et modificateur de l'œuf (`acheter_oeuf_a`). Sauvegarde version 8 (`nourriture`, `festin`, vides dans les anciennes).

## v0.22 : Préhistorique entre Mythique et Céleste, œuf d'aurore

Retour joueur (01/12) : avec l'œuf d'ambre il avait presque tous les Préhistoriques sans un seul Céleste ni Irréel, et la partie se finissait trop vite. Nouvel ordre : **Mythique < Préhistorique < Céleste < Irréel** (comparaisons, Poissodex, ouverture auto « X ou mieux », pitié, meilleur de deux de l'œuf doré, tri, jingles).

- Préhistorique : revenu de base **3 400/s** (220 000 avant ; ×2,27 au-dessus de Mythique, ×2,2 sous Céleste). Les Préhistoriques déjà possédés rapportent moins (voulu).
- Œuf d'ambre inchangé : 30 Md, 80 % Préhistorique, 12 % Céleste, 8 % Irréel ; gain moyen ≈ 6 800/s par œuf (au lieu de ≈ 180 k).
- **Œuf d'aurore** (nouveau, ajouté en dernier dans `OEUFS`) : **100 Md** (1e11), **45 % Préhistorique, 35 % Céleste, 20 % Irréel**, pitié **Irréel garanti en 20 œufs** (taux réel ≈ 20,2 %, séries qui vont au bout 1,4 %). Gain moyen ≈ 12 000/s par œuf : moins rentable que l'ambre neuf, meilleur dès le ~5e œuf d'ambre (pente du prix) ; c'est l'œuf de la chasse aux Irréels.
- Sauvegarde version 9 : les poissons gardent leur rareté (sauvée par son nom) ; `eclos` (par index de rareté) et `auto_rarete` sont remis dans le nouvel ordre par `migrer` (test `sauvegarde_v021_prehistorique_entre_mythique_et_celeste`).

Simulation (joueur glouton, n'économise pas plus d'un jour ; 600 h, mêmes 3 parties) :

| Jalon | v0.21 (1 / 2 / 3) | v0.22 (1 / 2 / 3) |
|---|---|---|
| 1er Céleste | 3 j 18 h / 5 j 19 h / 5 j 13 h | identique |
| 1er œuf d'ambre | 12 j 9 h / 13 j 19 h / 16 j 2 h | identique |
| 1er Irréel | 18 j 22 h / 14 j 21 h / 20 j 2 h | 17 j 23 h / 16 j 21 h / — |
| 1er œuf d'aurore | — | — / 22 j 12 h / — |
| Fin (25 j) | 47,1 / 54 / 59,8 M/s | 480 / 797 / 314 k/s |
| Index Normal (25 j) | 53 / 52 / 52 sur 61 | 43 / 44 / 41 sur 61 |

Même simulation prolongée à 4 000 h (166 j, lancée à la main) : 1er œuf d'aurore à 26 j / 22 j 12 h / 47 j 19 h ; revenu final 1,2 / 2,4 M/s / 679 k/s ; index Normal 50 / 55 / 47 sur 61, jamais complet (Jörmungandr, poids 0,35, et les derniers Irréels). Lecture : les jalons jusqu'à l'ambre ne changent pas ; ensuite la partie ne s'emballe plus (avant : ×100 du revenu dans les jours suivant le 1er ambre), Irréel et l'index Normal deviennent la chasse de plusieurs mois. Le joueur glouton plafonne parce qu'il n'économise jamais plus d'un jour ; un vrai joueur (gains hors ligne, économies) ira plus vite. Leviers si c'est trop long : prix de l'aurore (1e11), part d'Irréel de l'aurore (20 %), revenu Préhistorique.

## v0.22 (suite) : rareté Futuriste et œuf chromé

Demande (01/12) : une 10e rareté « Futuriste » (créatures de métal et de néon) avec son œuf. Ordre : Mythique < Préhistorique < **Futuriste** < Céleste < Irréel (Céleste et Irréel restent les deux meilleures).

- Futuriste : revenu de base **5 000/s** (×1,47 au-dessus de Préhistorique, ×1,5 sous Céleste). 8 espèces (requin-drone, micro-drone, globe-réacteur, crabe de titane, méduse à plasma, raie mécha, serpent-câble, baleine-forge), variantes de métal (laiton, carbone, céramique) qui gardent les néons.
- **Œuf chromé** (ajouté en dernier dans `OEUFS`, rangé par prix dans la boutique) : **60 Md** (6e10, entre l'ambre et l'aurore), **19 % Préhistorique, 70 % Futuriste, 9 % Céleste, 2 % Irréel**, pitié **Céleste ou mieux en 15 œufs**. Gain moyen ≈ 5 600/s par œuf : moins rentable que l'ambre (≈ 6 800/s, à cause de ses 8 % d'Irréel) → l'œuf de la collection Futuriste, pas un accélérateur.
- Sauvegarde version 10 : `eclos` reçoit un 0 à l'index 7 (Futuriste), `auto_rarete` ≥ 7 monte d'un cran ; œuf et pitié complétés à zéro (test `sauvegarde_v9_futuriste_entre_prehistorique_et_celeste`, et celui de la v0.21 suit les deux migrations).

Simulation (mêmes 3 parties) :

| Jalon | v0.22 sans Futuriste (1 / 2 / 3) | avec Futuriste (1 / 2 / 3) |
|---|---|---|
| Jalons jusqu'à 25 j (600 h) | — | identiques (l'œuf chromé n'est pas encore acheté) |
| Fin (25 j) | 480 / 797 / 314 k/s | 480 / 797 / 314 k/s |
| Index Normal (25 j) | 43 / 44 / 41 sur 61 | 43 / 44 / 41 sur 69 |
| 1er œuf chromé = 1er Futuriste (4 000 h) | — | 29 j 21 h / 29 j 23 h / 45 j (1er Futuriste 60 j) |
| Fin (166 j) | 1,2 / 2,4 / 0,68 M/s | 1,8 / 2,7 / 2,6 M/s |
| Index Normal (166 j) | 50 / 55 / 47 sur 61 | 62 / 63 / 61 sur 69 |

Essai écarté : 50 Md avec 3 % d'Irréel (1er chromé à 20-35 j, fin 2,0-3,4 M/s : trop facile). Leviers : prix du chromé, sa part d'Irréel, revenu Futuriste.

