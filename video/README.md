# Vidéos TikTok 2.5D

Vidéos verticales 1080x1920 : personnages 2D plats dans des décors 3D, calés sur une voix off. Tout est fait en code (Blender + Python), sans générateur vidéo IA payant.

| Fichier | Contenu |
|---|---|
| `PROMPTS.md` | Tous les prompts du site, avec une version française |
| `STRUCTURE.md` | Découpage de la vidéo de démo, recette et gabarit |
| `HOOKS.md` | Vues réelles par sujet, règles de hook, 10 histoires sourcées et un script |
| `demo-mannequin/` | Démo de 11,5 s : l'accroche du mannequin, sources du projet et voix |
| `HISTOIRES.md` | Vidéos produites, faits vérifiés et méthode pour en faire d'autres |
| `collant/`, `internet/`, `direct/` | Trois autres vidéos de 11 à 12 s, même style |
| `commun/` | Personnages, télé, étiquettes et décors partagés |
| `serre-voix.py`, `cale-voix.py` | Resserrer une voix, puis placer chaque mot |
| `voix-gemini.py` | Voix off avec Gemini (clé API nécessaire, quelques essais gratuits par jour) |
| `skill/2-5d-skill/` | Le skill d'origine, non modifié |
| `modele-moovo/` | Scène de départ à la DA Moovo TV (5 s, 2 plans), aperçu dans `planche.jpg` |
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
- **Machine cloud** : `bash video/setup-cloud.sh` installe tout (Blender via PyPI, paquets, moteur). Le modèle qui cale les mots sur la voix vient de Hugging Face : l'hôte doit être autorisé dans l'environnement.
- **Licence** : vidéos autorisées, y compris monétisées ou pour des clients. Revente du skill ou du moteur interdite, crédit à conserver : [historias-em-codigo par paullabs](https://github.com/paullabs/historias-em-codigo), skill par [@treyscalez](https://x.com/treyscalez).

## Partir de la scène Moovo

```powershell
$py = "$HOME\.2-5d-skill\venv\Scripts\python.exe"
$short = "$HOME\.claude\skills\2-5d-skill\scripts\short.py"
Copy-Item .\video\modele-moovo C:\shorts\moovo -Recurse
& $py $short proof C:\shorts\moovo A:40 B:112   # 2 images fixes
& $py $short sound C:\shorts\moovo
& $py $short draft C:\shorts\moovo              # brouillon animé
& $py $short final C:\shorts\moovo              # 1080x1920
```

Les couleurs et la lumière sont dans `plano.py` (`NOITE`, `VIRADA`), le décor et le téléviseur dans `mundo.py`, le héros dans `cena2d.py`.

## DA Moovo TV (validée le 30/12/2026)

![Nuit du logo, puis bascule magenta](modele-moovo/planche.jpg)

On garde la recette de `STRUCTURE.md`, mais pas l'univers émeus et désert, qui est celui de l'auteur.

- **Sujets** : histoires vraies et absurdes de la télé, du cinéma et des séries. Le lien avec l'appli est naturel, sans faire de pub dans l'histoire.
- **Monde** : la nuit du logo (`#030919` à `#2c4076`), avec des décors éclairés par les écrans : salon, plateau, régie, toits et antennes.
- **Bascule** : quand l'histoire tourne mal, la lumière passe au magenta et à l'orange du logo.
- **Héros** : un personnage récurrent en veste jaune `#ffd23f` et casquette rayée bleu nuit.
- **Objet fétiche** : le vieux téléviseur en bois, dont la mire reprend les cinq couleurs de la traînée du logo. Il peut revenir dans chaque vidéo.
- **Transitions** : objets de télé flous devant l'objectif (rideau de plateau, pile de cassettes, câble, pied de projecteur).
- **Sous-titres** : blanc gras à contour noir (Archivo Black, police du moteur). Passage en Montserrat 900 possible plus tard.
- **Fin** : logo Moovo TV et sa traînée, 1 s maximum, après la chute.

Pas de vraie personne reconnaissable ni de vraie marque ou chaîne à l'image.
