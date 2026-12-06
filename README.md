# @1faitparjour — vidéos faceless TikTok / Shorts

7 vidéos prêtes à poster (45–51 s, 1080x1920, voix off française, visuels IA).

| Fichier | Sujet |
|---|---|
| pieuvre_trois_coeurs.mp4 | La pieuvre et ses 3 cœurs |
| tour_eiffel_insolite.mp4 | La Tour Eiffel qui grandit |
| miel_ne_perime_jamais.mp4 | Le miel éternel |
| venus_jour_plus_long.mp4 | Vénus, le jour plus long que l'année |
| bananes_radioactives.mp4 | Les bananes radioactives |
| requins_avant_arbres.mp4 | Les requins plus vieux que les arbres |
| chambre_la_plus_silencieuse.mp4 | Le lieu le plus silencieux du monde |

## Pipeline de génération
- `facts.py` : textes affichés + scènes
- `narrations.py` : textes racontés (voix off)
- `build_audio.py` : synthèse vocale (edge-tts, voix Henri) + ambiance
- `render_video.py` / `render_batch.py` : rendu 1080x1920
- `img/v2..v8` : visuels IA

## Publication conseillée
1. 1 vidéo/jour, 12h–13h ou 18h–21h (heure de Paris)
2. Ajoute un son tendance à faible volume dans l'app TikTok
3. Hashtags : #lesaviezvous #faitinsolite #anecdote #fyp
4. Utilise la programmation native de TikTok (jusqu'à 10 jours à l'avance)
