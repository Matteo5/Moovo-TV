# Vidéos produites

Même style pour toutes : décor bleu nuit, bascule en magenta quand ça tourne mal, héros en veste jaune et casquette rayée, voix Gemini « Puck ».
Le code commun (personnages, télé, étiquettes) est dans `commun/`. Chaque dossier contient le projet complet de sa vidéo.

| Dossier | Histoire | Durée | Fin de l'accroche |
|---|---|---|---|
| `demo-mannequin` | Le mannequin qui était un vrai mort (1911-1976) | 11,5 s | Des gens ont payé pour le voir |
| `collant` | Le collant sur la télé (Suède, 1er avril 1962) | 11,1 s | Il n'y avait qu'une seule chaîne |
| `internet` | La vieille télé qui coupait Internet (Aberhosan, pays de Galles, 2020) | 12,2 s | Son propriétaire n'en savait rien |
| `direct` | L'homme interviewé en direct par erreur (Londres, 2006) | 12,3 s | Le poste, il ne l'a pas eu |

## Faits vérifiés et limites

**Collant.** La télé suédoise était en noir et blanc, avec une seule chaîne. Un expert a proposé de tendre un bas nylon sur l'écran pour voir en couleur, et des milliers de gens ont essayé : [Hoaxes.org](https://hoaxes.org/archive/permalink/instant_color_tv), [SVT](https://www.svt.se/nyheter/inrikes/farg-tv-borjade-som-ett-aprilskamt). Faits lus dans des résultats de recherche, ces deux pages étant bloquées depuis la session. « Collant » simplifie « bas nylon ».

**Internet.** Coupures chaque jour à 7 h pendant 18 mois, câbles changés sans effet, vieille télé trouvée grâce à un analyseur, propriétaire « mortifié » : [Openreach](https://www.openreach.com/news/second-hand-tv-wipes-out-broadband-for-entire-village), [Ofcom](https://www.ofcom.org.uk/spectrum/interference/old-tv-responsible-for-broadband-woes). Selon un article, des habitants ont dit avoir encore des problèmes ensuite : ne pas affirmer que tout a été réglé.

**Direct.** Venu pour un entretien d'embauche, il est pris pour l'expert attendu et interrogé en direct. Il n'a pas eu le poste : [Wikipédia](https://en.wikipedia.org/wiki/Guy_Goma_BBC_interview), [NPR](https://www.npr.org/2006/05/15/5405592/a-producers-nightmare). L'homme est vivant : ni son nom, ni son visage, ni la chaîne ne sont montrés. Le producteur l'a trouvé dans le hall et l'a confondu à cause du prénom. L'expert attendait ailleurs dans le bâtiment : la vidéo les met dans la même salle pour que l'erreur se comprenne. L'enlèvement par le bras est une image comique, il a suivi de lui-même.

## Faire une nouvelle vidéo

1. Écrire `voix.txt` (texte avec balises de ton) et `roteiro.tsv` (une phrase par ligne).
2. `python voix-gemini.py DOSSIER`, avec `GEMINI_API_KEY` dans l'environnement. Le modèle `gemini-3.8-flash-lite-tts` a son propre quota gratuit, mais lit parfois une balise à voix haute : réécouter le début.
3. `python serre-voix.py voix-brute.wav voix.wav` : silences coupés, lecture accélérée de 10 %.
4. `python cale-voix.py DOSSIER DOSSIER/voix.wav` : place chaque mot.
5. Écrire `plano.py`, `mundo.py`, `cena2d.py` et `som/cena.py`, puis `short.py proof`, `sound`, `draft`, `final`.

Changer de décor toutes les 2 à 3 secondes. Ne pas nommer une scène `D`, `F`, `S` ou `N` : ces lettres servent déjà au moteur.
