# -*- coding: utf-8 -*-
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serie_data import C, REF, EP
SUFFIX = " 35mm film look, shallow depth of field, natural skin texture, subtle film grain. No text, no subtitles, no logo."
def expand(s):
    return re.sub(r'\{(\w+)\}', lambda m: C[m.group(1)], s)
out=[]; total=0
for n in sorted(EP):
    titre, plans = EP[n]
    out.append(f"\n---\n\n## L'EFFET D'AMOUR — ÉPISODE {n:02d} : {titre}\n")
    for num, dur, refs, scene, vo in plans:
        f=f"ep{n:02d}_plan{num:02d}.mp4"
        if scene.startswith('CARTON'):
            out.append(f"### Plan {num} — {scene}  *(aucune génération : je le fais au montage)*\n"); continue
        total+=1
        ing = ' + '.join(dict.fromkeys(REF[r] for r in refs)) if refs else 'aucune (texte → vidéo)'
        out.append(f"### Plan {num} · garder {dur} s · fichier `{f}`\n**Ingrédients** : {ing}  \n**Voix off / dialogue** : {vo or '—'}\n```\nVertical 9:16. {expand(scene)}.{SUFFIX}\n```\n")
sf=open('../../superfamily/ep01/FLOW_PROMPTS_EP01.md',encoding='utf-8').read()
sf=sf.split('\n',1)[1]
sf_n=sf.count('## Case ')
head=f'''# PROMPTS DE PRODUCTION — L'Effet d'Amour (20 épisodes) + Super Family EP01

Total à générer : **{total} plans** pour *L'Effet d'Amour* + **{sf_n} cases** pour Super Family EP01.

## 1. Réglages Google Flow (pour TOUS les plans)
| Réglage | Valeur |
|---|---|
| Modèle | Veo 3.1 Lite (ou Fast si Lite n'est pas proposé dans le mode) |
| Format | **9:16** pour L'Effet d'Amour · format de la case pour Super Family |
| Son | **DÉSACTIVÉ** (sinon : échecs de génération, musique et voix parasites) |
| Durée | 8 s · 1 vidéo par prompt |
| Mode | **Ingrédients → vidéo** avec les planches indiquées (Images → vidéo pour Super Family, la case en première image) |

## 2. Les planches de référence (dossier `film-effet-damour/references/`)
Mettez **toujours** les planches indiquées en ingrédient : c'est ce qui garde les visages identiques.
| Personnage | Fichier |
|---|---|
| H (23 ans) | H-reference.webp |
| H (13-16 ans) | H-16ans-reference.jpg |
| Béa (23 ans / 17 ans) | Bea-reference.webp / Bea-17ans-reference.jpg |
| KALL, Zed, Anis (23 ans) | KALL-reference.jpg, Zed-reference.jpg, Anis-reference.jpg |
| KALL, Zed, Anis (17 ans) | KALL-17ans-reference.jpg, Zed-17ans-reference.jpg, Anis-17ans-reference.jpg |
| Safaa | Safaa-reference.jpg |
| Mère, père (maison), sœur, frère (16 ans) | Mere-maison-reference.jpg, Pere-maison-reference.jpg, Soeur-reference.png, Frere-16ans-reference.jpg |
| Calligraphe · Minou · mère de Béa · N. | Calligraphe-reference.png · Minou-reference.jpg · Mere-de-Bea-reference.jpg · N-reference.jpg |

## 3. Règles
- **Un plan = un fichier**, nommé comme indiqué (`ep02_plan05.mp4`…). Envoyez-les-moi par épisode : je monte les 3 langues.
- Si un visage change : relancez le même prompt (2 à 3 essais par plan, c'est normal).
- Les plans marqués « (personnage) … » avec ses lèvres qui bougent recevront la voix au montage.
- Ne demandez jamais de parapluie, de texte ou de musique dans Flow.
'''
open('PROMPTS_SERIE_COMPLETE.md','w',encoding='utf-8').write(head+''.join(out)+"\n---\n\n# SUPER FAMILY — EP01 « La Nuit des 10 clés » (40 cases)\n"+sf)
print(total, sf_n)
