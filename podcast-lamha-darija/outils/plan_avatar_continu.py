"""Méthode « avatar en continu » (multi-caméra) pour un épisode darija dont la voix est générée.
usage: plan_avatar_continu.py <EPxx-timeline.json> <EPxx-voix-Ashraf.mp3> <dossier sortie>
- Toute la durée est couverte par l'avatar ; la caméra change à chaque plan avatar (A/B/C du script parlé),
  les plans faceless gardent la caméra en cours.
- Cartes de titre : en surimpression 3,5 s au début de chaque plan « carte titre ».
Sortie : plan.json et camA/B/C.mp3 (concaténation des tranches de chaque caméra, à envoyer à HeyGen)."""
import json, subprocess, sys, os
tl, voix, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
T = json.load(open(tl)); segs = T['segments']; total = T['duree']
ranges, cam = [], 'A'
for i, s in enumerate(segs):
    if s['plan'] == 'avatar' and s.get('angle'): cam = s['angle']
    start = 0.0 if i == 0 else segs[i]['start']
    end = segs[i + 1]['start'] if i + 1 < len(segs) else total
    if ranges and ranges[-1]['cam'] == cam: ranges[-1]['end'] = end
    else: ranges.append({'start': round(start, 2), 'end': round(end, 2), 'cam': cam})
offs = {'A': 0.0, 'B': 0.0, 'C': 0.0}
for r in ranges: r['offset'] = round(offs[r['cam']], 2); offs[r['cam']] += r['end'] - r['start']
cards = [{'start': s['start'], 'duree': 3.5, 'titre': s['titre']} for s in segs if s['plan'] == 'faceless' and not s.get('broll') and s.get('titre')]
# voix v2 : les titres sont fusionnés au début du segment suivant (champ « carte »)
cards += [{'start': s['start'], 'duree': 3.5, 'titre': s['carte']} for s in segs if s.get('carte')]
cards.sort(key=lambda c: c['start'])
json.dump({'episode': T['episode'], 'titre': T['titre'], 'duree': total, 'cameras': {k: round(v, 1) for k, v in offs.items()},
           'plans': ranges, 'cartes': cards}, open(f'{out}/plan.json', 'w'), ensure_ascii=False, indent=1)
for c in 'ABC':
    sl = [r for r in ranges if r['cam'] == c]
    if not sl: continue
    fc = ''.join(f"[0:a]atrim={r['start']}:{r['end']},asetpts=PTS-STARTPTS[a{i}];" for i, r in enumerate(sl))
    fc += ''.join(f'[a{i}]' for i in range(len(sl))) + f'concat=n={len(sl)}:v=0:a=1[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voix, '-filter_complex', fc, '-map', '[o]', '-b:a', '128k', f'{out}/cam{c}.mp3'], check=True)
print(T['episode'], round(total / 60, 1), 'min', {k: round(v / 60, 1) for k, v in offs.items()}, len(cards), 'cartes')
