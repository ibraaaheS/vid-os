# Vidéos faceless TikTok / Shorts

Génération automatique de vidéos verticales « Faits insolites » sans montrer de visage, 100% gratuit.

## Contenu
- `lac_natron_fait_insolite.mp4` : première vidéo prête à poster (26 s, 1080x1920)
- `make_video.py` : script Python qui régénère la vidéo (modifiable pour d'autres faits)
- `img/` : les visuels IA de fond

## Comment poster
1. Télécharge le fichier mp4 (bouton Download sur GitHub).
2. Publie sur TikTok en ajoutant un son tendance directement dans l'app (booste la portée).
3. Hashtags conseillés : #lesaviezvous #faitinsolite #anecdote #tanzanie

## Générer d'autres vidéos
```bash
pip install imageio-ffmpeg pillow matplotlib
python3 make_video.py
```
Modifie la liste `SCENES` dans `make_video.py` pour changer le texte et les images.
