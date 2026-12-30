# Prompts 2-5d-skill

Relevés sur https://2-5d-skill.pages.dev/ le 30/12/2026 (auteur : @treyscalez). Pour chaque étape : le prompt d'origine, puis ma version française à envoyer telle quelle. Un prompt à la fois : Claude s'arrête après chaque étape pour validation.

## Tout en un

> use 2-5d-skill. find me 10 true stories that sound made up, w/ a source for each. i'll pick 1, then take me through it stage by stage until i have a finished short

**FR :** Utilise 2-5d-skill. Trouve-moi 10 histoires vraies qui ont l'air inventées, avec une source pour chacune. J'en choisis une, puis guide-moi étape par étape jusqu'à la vidéo finie. Voix et sous-titres en français.

Celui-ci suffit si Claude mène. Les suivants sont les mêmes étapes, à la main.

## 1. Préparer l'ordinateur

> use 2-5d-skill. check if my computer has blender 5, python and ffmpeg. for anything missing, tell me the size and where it comes from, and ask me before you install it

**FR :** Utilise 2-5d-skill. Vérifie si mon ordinateur a Blender 5, Python et FFmpeg. Pour ce qui manque, donne la taille et la provenance, et demande-moi avant d'installer.

> set up the engine, start the short example story that comes w/ it and show me 2 stills so i know everything works

**FR :** Installe le moteur, démarre la petite histoire d'exemple fournie et montre-moi 2 images fixes pour vérifier que tout marche.

## 2. Trouver l'histoire

> find me 10 true stories that sound made up. 1 line and 1 source each

**FR :** Trouve-moi 10 histoires vraies qui ont l'air inventées. 1 ligne et 1 source chacune.

> write number 4 as a voiceover script, 90 words or less, w/ the weirdest part in the first sentence. check every name, date and number against a source and tell me what the script leaves out

**FR :** Écris la numéro 4 en script de voix off, 90 mots maximum, avec le plus étrange dans la première phrase. Vérifie chaque nom, date et nombre avec une source, et dis-moi ce que le script laisse de côté.

À faire avant l'enregistrement : un chiffre faux découvert après oblige à tout réenregistrer.

## 3. Caler la voix

> my recording is voice.mp3 in this folder. find the frame where every word starts and list them for me

**FR :** Mon enregistrement est voice.mp3 dans ce dossier, en français (`--lang fr`). Trouve l'image où commence chaque mot et liste-les.

Le skill est réglé sur l'anglais par défaut : garde la mention `--lang fr`. Utilise ta voix, ou un service qui autorise l'usage commercial.

## 4. Découpage

> make a shot plan. for every scene give me the words, what's on screen, the camera move and the joke, w/ the exact frame the joke lands on. don't build anything until i say ok

**FR :** Fais un découpage. Pour chaque scène : les mots, ce qu'on voit, le mouvement de caméra et le gag, avec l'image exacte où il tombe. Ne construis rien avant mon ok.

## 5. Images fixes

> build the scenes and show me 1 still from each, on the frame where the joke lands. check that nothing covers a face, a sign or the joke

**FR :** Construis les scènes et montre-moi 1 image de chacune, au moment où le gag tombe. Vérifie que rien ne cache un visage, un panneau ou le gag.

> in scene C the gun covers the major's face. move it and show me the same frame again

**FR (modèle de correction) :** Dans la scène C, [l'objet] cache le visage de [perso]. Déplace-le et remontre-moi la même image.

## 6. Brouillon

> make the small draft w/ sound. look at the last second of every scene, list anything that looks off and fix it before you show me

**FR :** Fais le petit brouillon avec le son. Regarde la dernière seconde de chaque scène, liste ce qui cloche et corrige avant de me le montrer.

## 7. Rendu final

> tell me how long the final render will take on this computer, then start it in the background

**FR :** Dis-moi combien de temps prendra le rendu final sur cet ordinateur, puis lance-le en arrière-plan.

PC branché, capot ouvert, veille désactivée.

> my laptop went to sleep. carry on from the last finished frame

**FR :** Mon PC s'est mis en veille. Reprends à la dernière image terminée.

## 8. Contrôle et publication

> check the finished video for black frames, flashes, length and loudness, then show me a sheet w/ frames from every scene

**FR :** Contrôle la vidéo finie (images noires, flashs, durée, volume), puis montre-moi une planche avec des images de chaque scène.

Regarde-la une fois en entier avec le son avant de publier.

> save the main character as a big transparent png w/ a shocked face, turned a little to the side

**FR :** Enregistre le personnage principal en grand PNG transparent, visage choqué, légèrement tourné. (Utile pour les miniatures.)
