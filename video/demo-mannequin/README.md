# Démo « Le mannequin », version 2 (11,5 s)

L'accroche de l'histoire d'Elmer McCurdy, en quatre scènes.

| Scène | Images | Texte | À l'écran |
|---|---|---|---|
| A | 0-143 | « Cet homme vient d'arracher le bras d'un mort ! Et il ne le sait pas encore. Pour lui, c'est un mannequin. Sauf que dedans… il y a un » | Le bras casse à 0,6 s. Étiquette « VRAI MORT ». Le héros ne se doute de rien. |
| B | 143-182 | « os ! Ce mort, » | Coupe franche sur « os », décor magenta, l'équipe s'enfuit. |
| C | 182-251 | « c'est Elmer. Braqueur de trains, abattu en 1911. » | Avis de recherche, trois impacts, tampon 1911. |
| G | 251-344 | « Et le pire ? Pendant des années, des gens ont payé pour le voir ! » | Fête foraine, enseigne « 5 CENTS », pluie de pièces. |

## Refaire la vidéo

Copier ce dossier dans `~/shorts/mannequin`, puis `short.py sound`, `draft`, `final` et `qa` (voir `../README.md`).

Changer la voix décale tout : relancer `short.py voice` et recaler les images `SNAP`, `TAG`, `WAVE`, `BONE`, `DEAD`, `SHOT`, `YEAR` et `PAY` dans `plano.py`, puis les clés de `cena2d.py` et `som/cena.py`. `som/legendas.tsv` a été regroupé à la main.

## Voix

Gemini 3.8 Flash TTS, voix Puck, avec les balises de ton de `voix.txt`. Silences resserrés puis lecture accélérée de 10 %.

## Sources

- Bras cassé en 1976 sur un tournage télé, os visible, mort en 1911 : [History.com](https://www.history.com/articles/elmer-mccurdy-mummy-dead-outlaw), [Snopes](https://www.snopes.com/fact-check/dead-man-gawking/).
- [Gizmodo](https://gizmodo.com/the-strange-odyssey-of-an-oklahoma-outlaws-long-lost-l-1738147139) hésite entre un doigt et un bras.
- Inventés pour le dessin : le nom du train fantôme, les sangles, les visages, l'affiche. Le vrai corps était pendu au plafond ; la corde est remplacée par des sangles de marionnette. La foire et l'entrée à 5 cents (d'abord chez le croque-mort) sont réunies dans une seule scène.
