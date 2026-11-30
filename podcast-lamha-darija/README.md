# لمحة بالدارجة — production

Version en darija marocaine du podcast « برنامج لمحة » (épisodes arabes du catalogue OULBIG).

## Format vidéo
- 16:9, 3 à 6 min par épisode.
- `[AVATAR]` : l'avatar OULBIG (image de référence fournie) parle face caméra.
- `[FACELESS: …]` : transition faceless, image Canva plein écran, voix off continue, titre de la règle à l'écran.
- Intro et outro faceless avec le logo « لمحة » et OULBIG.

## Épisodes (scripts dans `scripts/`)
| # | Titre darija | Épisode arabe d'origine |
|---|---|---|
| 1 | 10 طرق باش تولّي شخص كيجبد الاهتمام | 3V9PQ8LajGg / EvFKU_UsPts |
| 2 | بدّل حياتك بطاقة القدرة والإرادة | RP3mmjQaQF0 |
| 3 | 40 عادة كتبدّل حياتك | g5uIuPt9i9g |
| 4 | الخروج من منطقة الراحة | glI2s87EA88 |
| 5 | ما تضيّعش وقتك | f2uLURTQx1c |
| 6 | بدّل حياتك فستة أيام | CPmeF8C1kp4 |
| 7 | قواعد باش تكون الهضرة أحسن | RonVESCbCSs |
| 8 | عادات صغار، تبدّلات كبار | dNyzmLbsrME |
| 9 | بدا حياتك دابا | hHBZxaukdqE |
| 10 | قرا باش تكبر | zHAYyAd7X4g |
| 11 | ولّي مليونير، وبدا اليوم | z06GdrM338E |
| 12 | الحب، أكبر مدرسة | 4HwmJVdsb5c |
| 13 | عيش اللحظة | Dhk9IHPxp8w / J-jbPi_JYyY |
| 14 | ولّي إنسان جديد | HJvcm0rrvOI |
| 15 | اللحظات اللي كتبدّل كلشي | x3Rk98KlLV0 |
| 16 | وصفة السعادة | LrOFTqWfZFE |
| 17 | فنّ العيش | Qt72Eu59n4w |
| 18 | وقف باش تزيد لقدّام | MNhCV4N-Q3k |
| 19 | التحرّر: ربعة ديال المراحل | 6ghzn3t3G7o |
| 20 | التفكير، أكبر قوة فيك | 3xOJbvRd2w4 |
| 21 | فيقة الوعي | if84Wa6vXiw |
| 22 | التحدّي: العقبة اللي كتبيّنك | DfQ7KKAJXJQ |

Les épisodes arabes n'ont pas de sous-titres YouTube : les scripts sont écrits en darija à partir du thème de chaque épisode, pas traduits mot à mot.

## Décisions (validées)
- Démarrage par 2 épisodes test : épisodes 1 et 2.
- Texte lu par la voix : darija **vocalisée (مشكول)** pour une meilleure prononciation → `voix/`.
- Formats : vidéo 16:9 + Shorts 9:16 (2 Shorts par épisode) → `shorts/`.
- Publication : **publique**.
- Playlist : « لمحة بالدارجة ».


## Règles de contenu visuel (toutes langues)
- **Jamais de boissons alcoolisées** (vin, bière, cocktail, verre à pied, bar) dans les images, cartes de titre, décors ou B-roll.
- **Jamais de nudité** ni de tenue suggestive.
- Boissons autorisées : thé, café, eau, jus. Chaque prompt d'image (Canva, HeyGen) le précise explicitement, et chaque carte est vérifiée avant montage.

## Reste à faire
1. Connecter la chaîne YouTube @OULBIG à vidIQ (autorisation Google).
2. Connecter un outil d'avatar parlant (HeyGen, D-ID…) pour animer l'avatar sur la voix.
3. Voix darija : enregistrement ou voix clonée.
4. Montage (avatar + transitions Canva + titres), puis publication dans une playlist « لمحة بالدارجة ».

## Transitions faceless Canva (épisode 1, 16:9)
| Plan | Media ID Canva |
|---|---|
| Intro — lever de soleil | MAHcHWFIt1k |
| 1 — سمع مزيان (thé, mains) | MAHcHdpYpSU |
| 2 — بقا كتعلم (livres, carnet) | MAHcHbW0hew |
| 3 — جرّب حوايج جداد (sac, carte) | MAHcHeUasLg |
| 4 — كون عندك رأي (journal) — ⚠ texte « Cher journal » en français visible | MAHcHRdC6Eo |
| 5 — حكي القصص (table marocaine) | MAHcHfhX7QY |
| 6 — عندك شغف (atelier, oud) | MAHcHdXfXcU |
| 7 — كون راسك (miroir marocain) | MAHcHWDQwBs |
| 8 — الضحكة والتواضع (médina, de dos) | MAHcHSS95O4 |
| 9 — اهتم بالناس (poignée de main) | MAHcHd4J3fo |
| 10 — عيش حياتك (sentier, coucher de soleil) | MAHcHWxdolI |
| Outro — calligraphie « لمحة » — ⚠ vérifier l'orthographe de la calligraphie générée | MAHcHUJtTLs |

Ces plans génériques (lever de soleil, livres, mains, sentier, logo) sont réutilisables dans les autres épisodes.

## Saison alignée sur les fichiers Word (mise à jour)
- Source : `Episode word.zip` sur le Drive (fichiers « Etincelle_EPxx_5langues »), épisodes 1 à 36 (+ 25B, 33.1, 33.2, 33.3).
- La numérotation darija suit désormais L'Étincelle et The Spark. L'ancienne numérotation (catalogue arabe) est archivée dans `scripts/archive-ancienne-numerotation/`.
- `data/saison.py` : correspondance épisode → fichier Word, titres FR / EN / darija.
- `episodes/darija/EPxx.txt` : texte darija de référence (section darija du Word ; épisodes 2 et 3 écrits à partir de l'arabe et du français, faute de section darija).
- `episodes/oral/EPxx.json` : script parlé (plans avatar / faceless, caméra A/B/C, balises Eleven v3, outro « دير j'aime »).
- `outils/build_saison.py` régénère tout ; `outils/mkdoc.sh` produit les Word/PDF ; `outils/voix_episode.py` génère la voix (Ashraf, Eleven v3).
- Livrables Word + PDF dans `livrables/` : scripts darija 1–36, scripts parlés 28–36 (et 1–36), descriptions YouTube 1–36, plan de production (budget HeyGen, plateaux, tenues).
- Les vidéos darija déjà montées (épisodes 1 et 2) suivent l'ancien script court ; les nouvelles versions alignées sont dans `episodes/`.
