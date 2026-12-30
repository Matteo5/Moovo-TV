# Vidéos produites

Chaque vidéo dure plus d'une minute : l'accroche (11 à 12 s, dossiers ci-dessous) puis la suite de l'histoire (environ 50 s, dossier `longs/`), collées par `longs/joindre.sh`.

Même style pour toutes : décor bleu nuit, bascule en magenta quand ça tourne mal, héros en veste jaune et casquette rayée, voix Gemini « Puck ».
Le code commun (personnages, télé, étiquettes) est dans `commun/`. Chaque dossier contient le projet complet de sa vidéo.

| Dossier | Histoire | Accroche | Durée totale prévue | Fin de l'accroche |
|---|---|---|---|---|
| `demo-mannequin` | Le mannequin qui était un vrai mort (1911-1976) | 11,5 s | 62 s | Des gens ont payé pour le voir |
| `collant` | Le collant sur la télé (Suède, 1er avril 1962) | 11,1 s | 63 s | Il n'y avait qu'une seule chaîne |
| `internet` | La vieille télé qui coupait Internet (Aberhosan, pays de Galles, 2020) | 12,2 s | 63 s | Son propriétaire n'en savait rien |
| `direct` | L'homme interviewé en direct par erreur (Londres, 2006) | 12,3 s | 64 s | Le poste, il ne l'a pas eu |

## Faits vérifiés et limites

**Collant.** La télé suédoise était en noir et blanc, avec une seule chaîne. Un expert a proposé de tendre un bas nylon sur l'écran pour voir en couleur, et des milliers de gens ont essayé : [Hoaxes.org](https://hoaxes.org/archive/permalink/instant_color_tv), [SVT](https://www.svt.se/nyheter/inrikes/farg-tv-borjade-som-ett-aprilskamt). Faits lus dans des résultats de recherche, ces deux pages étant bloquées depuis la session. « Collant » simplifie « bas nylon ».

**Internet.** Coupures chaque jour à 7 h pendant 18 mois, câbles changés sans effet, vieille télé trouvée grâce à un analyseur, propriétaire « mortifié » : [Openreach](https://www.openreach.com/news/second-hand-tv-wipes-out-broadband-for-entire-village), [Ofcom](https://www.ofcom.org.uk/spectrum/interference/old-tv-responsible-for-broadband-woes). Selon un article, des habitants ont dit avoir encore des problèmes ensuite : ne pas affirmer que tout a été réglé.

**Direct.** Venu pour un entretien d'embauche, il est pris pour l'expert attendu et interrogé en direct. Il n'a pas eu le poste : [Wikipédia](https://en.wikipedia.org/wiki/Guy_Goma_BBC_interview), [NPR](https://www.npr.org/2006/05/15/5405592/a-producers-nightmare). L'homme est vivant : ni son nom, ni son visage, ni la chaîne ne sont montrés. Le producteur l'a trouvé dans le hall et l'a confondu à cause du prénom. L'expert attendait ailleurs dans le bâtiment : la vidéo les met dans la même salle pour que l'erreur se comprenne. L'enlèvement par le bras est une image comique, il a suivi de lui-même.

## Versions longues : ce que la suite ajoute

**Mannequin.** Le raté du train, les années en foire, la découverte de 1976, l'enterrement sous le béton.
**Collant.** L'explication de l'expert, la famille qui bouge la tête, le poisson d'avril, la vraie couleur le 1er avril 1970, les spaghettis de 1957.
**Internet.** Les techniciens, les câbles changés, la marche sous la pluie à 6 h, le signal de 7 h pile, la vieille télé.
**Direct.** Le même prénom, le maquillage, les questions sur le verdict, l'entretien passé quand même. Non confirmés en ligne, à garder en tête : le vrai expert qui le voit sur un écran, le maquillage et les « millions de vues ».

Chaque suite se termine sur l'image qui ouvre l'accroche, pour que la vidéo boucle.

## Faire une nouvelle vidéo

1. Écrire `voix.txt` (texte avec balises de ton) et `roteiro.tsv` (une phrase par ligne).
2. `python voix-gemini.py DOSSIER`, avec `GEMINI_API_KEY` dans l'environnement. Le modèle `gemini-3.8-flash-lite-tts` a son propre quota gratuit, mais lit parfois une balise à voix haute : réécouter le début.
3. `python serre-voix.py voix-brute.wav voix.wav` : silences coupés, lecture accélérée de 10 %.
4. `python cale-voix.py DOSSIER DOSSIER/voix.wav` : place chaque mot.
5. Écrire `plano.py`, `mundo.py`, `cena2d.py` et `som/cena.py`, puis `short.py proof`, `sound`, `draft`, `final`.

Changer de décor toutes les 2 à 3 secondes. Ne pas nommer une scène `D`, `F`, `S` ou `N` : ces lettres servent déjà au moteur.

Pour la version longue, en plus :

- `longs/commun/` contient les décors (`suite3d.py`), personnages et bulles (`suite2d.py`) et musiques (`suite_som.py`) réutilisables.
- `python longs/commun/blocs.py DOSSIER IMAGES` découpe les sous-titres.
- `longs/pv.sh DOSSIER "SCENE:image"` montre des images fixes ; `longs/dry.py` joue toute l'animation sur fond vide et trouve les plantages en une minute.
- `python commun/short36.py final DOSSIER --lanes 3` rend la vidéo. Compter environ 2 h pour 50 s sur un processeur à 4 cœurs. `longs/queue.sh` enchaîne tous les rendus et reprend là où il s'est arrêté ; `longs/planche.sh VIDEO SORTIE.jpg 21 10` fait une planche de contrôle.
- Les scripts cherchent les projets dans `~/shorts/` : y copier `commun/`, `longs/` et les accroches.
