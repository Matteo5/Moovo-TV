# Démo « Le mannequin » (9,3 s)

L'accroche de l'histoire d'Elmer McCurdy, en trois scènes.

| Scène | Images | Texte | À l'écran |
|---|---|---|---|
| A | 0-139 | « En 1976, une équipe de télé casse le bras d'un mannequin. Dedans… il y a un » | Le héros tire sur le bras. Il casse à l'image 71. |
| B | 139-197 | « os ! Ce mannequin, c'est un vrai mort ! » | Coupe franche sur « os », décor magenta, l'équipe s'enfuit. |
| C | 197-278 | « Elmer, braqueur de trains, abattu en 1911. » | Avis de recherche, trois impacts, tampon 1911. |

## Refaire la vidéo

Copier ce dossier dans `~/shorts/mannequin`, puis `short.py sound`, `draft`, `final` et `qa` (voir `../README.md`).

Changer la voix décale tout : relancer `short.py voice` et recaler les images `SNAP`, `BONE`, `DEAD`, `SHOT` et `YEAR` dans `plano.py`, puis les clés de `cena2d.py` et `som/cena.py`. `som/legendas.tsv` a été regroupé à la main.

## Voix

Provisoire : modèle libre Supertonic 3, voix M1, licence OpenRAIL-M. Sa licence demande de signaler que la voix est générée par IA. Pour que « os » soit bien prononcé, le texte envoyé à la voix est « osse ».

Prévu : `../voix-gemini.py` (il faut une clé API Gemini).

## Sources

- Bras cassé en 1976 sur un tournage télé, os visible, mort en 1911 : [History.com](https://www.history.com/articles/elmer-mccurdy-mummy-dead-outlaw), [Snopes](https://www.snopes.com/fact-check/dead-man-gawking/).
- [Gizmodo](https://gizmodo.com/the-strange-odyssey-of-an-oklahoma-outlaws-long-lost-l-1738147139) hésite entre un doigt et un bras.
- Inventés pour le dessin : le nom du train fantôme, les sangles, les visages, l'affiche. Le vrai corps était pendu par le cou ; ce n'est pas montré.
