# Projet Kivy : Android + iOS

## Où mettre quoi
- `app/` : ton code (`main.py` obligatoire), fichiers `.kv`, modules, tout le reste
- `app/assets/` : images, sons, polices, données
- `ressources/icon.png` (1024×1024) et `presplash.png` : à remplacer si tu veux
- `requirements.txt` : bibliothèques supplémentaires

## Compiler
1. Crée un dépôt GitHub avec une branche `main`, envoie **tout** ce dossier (`.github` compris, avec GitHub Desktop ou git).
2. Onglet **Actions** : les deux compilations se lancent seules (la première est longue).
3. Ouvre une compilation terminée, section **Artifacts** : télécharge l'APK ou l'IPA.

## En ligne de commande
    git init
    git add .
    git commit -m "Premier envoi"
    git branch -M main
    git remote add origin https://github.com/TON_PSEUDO/TON_DEPOT.git
    git push -u origin main

## Limites
- APK de test (debug) : installable directement, pas publiable sur le Play Store.
- IPA **non signée** : à signer pour l'installer (Sideloadly, AltStore, avec un identifiant Apple). L'App Store exige un compte développeur Apple payant.
- Une bibliothèque contenant du C ne marche que s'il existe une « recette » Android et iOS.
- Nom, identifiant et version : dans `buildozer.spec` (facultatif).
