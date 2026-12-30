# Vidéos TikTok 2.5D

Vidéos verticales 1080x1920 : personnages 2D plats dans des décors 3D, calés sur une voix off. Tout est fait en code (Blender + Python), sans générateur vidéo IA payant.

| Fichier | Contenu |
|---|---|
| `PROMPTS.md` | Tous les prompts du site, avec une version française |
| `STRUCTURE.md` | Découpage de la vidéo de démo, recette et gabarit |
| `skill/2-5d-skill/` | Le skill d'origine, non modifié |
| `install.ps1` | Installation sur Windows |
| `setup-cloud.sh`, `blender-headless.py` | Installation sur une machine Linux / Claude Code cloud |

## Installer sur Windows

```powershell
cd C:\chemin\vers\Moovo-TV
powershell -ExecutionPolicy Bypass -File .\video\install.ps1
mkdir C:\shorts
```

Le script installe Python 3.13, FFmpeg et Blender 5 s'ils manquent, copie le skill dans `~\.claude\skills`, puis télécharge le moteur de dessin et ses paquets Python. Redémarre ensuite Claude Code, ouvre-le dans `C:\shorts` et envoie le premier prompt de `PROMPTS.md`.

Garde un chemin court : les chemins longs font échouer des fichiers, parfois sans message d'erreur.

## À savoir

- **Rendu lent sans carte graphique** : l'auteur annonce 11 h 30 pour 48 s sur un portable i7. L'option `--gpu` existe, mais elle est expérimentale sous Windows.
- **Voix** : à enregistrer soi-même (ou service avec droits commerciaux). Le modèle qui cale les mots (environ 500 Mo) se télécharge à la première utilisation. En français, ajouter `--lang fr`.
- **Machine cloud** : `bash video/setup-cloud.sh` installe Blender (via PyPI) et les paquets. Le moteur de dessin s'installe à part : `~/.2-5d-skill/venv/bin/python video/skill/2-5d-skill/scripts/short.py setup`.
- **Licence** : vidéos autorisées, y compris monétisées ou pour des clients. Revente du skill ou du moteur interdite, crédit à conserver : [historias-em-codigo par paullabs](https://github.com/paullabs/historias-em-codigo), skill par [@treyscalez](https://x.com/treyscalez).

## Proposition de DA Moovo TV (à valider)

On garde la recette de `STRUCTURE.md`, mais pas l'univers émeus et désert, qui est celui de l'auteur.

- **Sujets** : histoires vraies et absurdes de la télé, du cinéma et des séries. Le lien avec l'appli est naturel, sans faire de pub dans l'histoire.
- **Monde** : la nuit du logo (`#030919` à `#2c4076`), avec des décors éclairés par les écrans : salon, plateau, régie, toits et antennes.
- **Bascule** : quand l'histoire tourne mal, la lumière passe au magenta et à l'orange du logo.
- **Héros** : un personnage récurrent en jaune `#ffd23f`, couleur absente du décor bleu.
- **Transitions** : objets de télé flous devant l'objectif (rideau de plateau, pile de cassettes, câble, pied de projecteur).
- **Sous-titres** : Montserrat 900, blanc froid `#f3f5ff`, contour `#030919`.
- **Fin** : logo Moovo TV et sa traînée, 1 s maximum, après la chute.

Pas de vraie personne reconnaissable ni de vraie marque ou chaîne à l'image.
