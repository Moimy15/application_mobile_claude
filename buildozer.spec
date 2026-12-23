[app]
# Nom affiché, identifiant et version (utilisés par Android ET iOS)
title = Mon App
package.name = monapp
package.domain = org.example
version = 1.0.0

source.dir = app
# Vide = TOUS les fichiers de app/ sont embarqués
source.include_exts =
icon.filename = %(source.dir)s/../ressources/icon.png
presplash.filename = %(source.dir)s/../ressources/presplash.png

# Bibliothèques : ajoute-les dans requirements.txt, pas ici
requirements = python3==3.11.5,hostpython3==3.11.5,kivy==2.3.1
orientation = portrait
fullscreen = 1

android.permissions = INTERNET
android.api = 36
android.minapi = 24
android.ndk = 28c
android.ndk_api = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
# Remplis automatiquement par GitHub Actions
android.sdk_path =
android.skip_update = False
p4a.branch = develop
p4a.commit = 699e62353398b08aaa18eb6695b6cc49c4628f69

[buildozer]
log_level = 2
warn_on_root = 1
