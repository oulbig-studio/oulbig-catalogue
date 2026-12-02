"""Construit la liste des scènes d'un épisode darija pour le montage animé (présence avatar ≈ 50 %).
usage: scenes.py <EPxx-timeline.json> <episodes/oral/EPxx.json> <sortie scenes.json> [part_avatar=0.5]"""
import json, re, sys
tl, oral, out = sys.argv[1:4]; PART = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5
T = json.load(open(tl)); O = {s['id']: s for s in json.load(open(oral))['segments']}
clean = lambda t: re.sub(r'\s+', ' ', re.sub(r'\[[a-z ]+\]', '', t)).strip()
def sentences(t):
    parts = [p.strip() for p in re.split(r'(?<=[.؟?!])(?<!\.\.)\s+', clean(t)) if p.strip()]
    return parts or [clean(t)]
segs = T['segments']; n = len(segs); scenes = []
last_avatar = max(i for i, s in enumerate(segs) if s['plan'] == 'avatar' and i < n - 2) if n > 2 else n - 1
for i, s in enumerate(segs):
    a, b = s['start'], (segs[i + 1]['start'] if i + 1 < n else T['duree'])
    cam = s.get('angle') or 'A'
    if s['plan'] == 'faceless' and not s.get('broll'):
        scenes.append({'type': 'titre', 'start': a, 'end': b, 'titre': s.get('titre') or clean(O[s['id']]['texte'])}); continue
    if s.get('carte'):  # voix v2 / fusion : le titre est lu au début du segment
        tt = clean(s['carte']); body = clean(O[s['id']]['texte']); td = (b - a) * (len(tt) + 2) / (len(tt) + 2 + len(body))
        td = max(2.5, min(td, 4.0)); scenes.append({'type': 'titre', 'start': a, 'end': a + td, 'titre': s['carte']}); a = a + td
    intro_outro = i == 0 or i == n - 1
    if s['plan'] == 'avatar' and intro_outro:
        scenes.append({'type': 'avatar', 'start': a, 'end': b, 'cam': cam}); continue
    # corps : avatar sur la première partie, puis phrases clés animées, synchronisées au prorata des caractères
    ph = sentences(O[s['id']]['texte']); tot = sum(len(p) for p in ph); t = a; timed = []
    for p in ph:
        d = (b - a) * len(p) / tot; timed.append({'t': round(t, 2), 'fin': round(t + d, 2), 'texte': p}); t += d
    cut = a + (b - a) * PART if s['plan'] == 'avatar' else a
    cut = min((p['t'] for p in timed if p['t'] >= cut), default=b)
    if cut > a: scenes.append({'type': 'avatar', 'start': a, 'end': cut, 'cam': cam})
    rest = [p for p in timed if p['t'] >= cut]
    if rest:
        style = 'liste' if len(rest) >= 5 and max(len(p['texte']) for p in rest) < 90 else 'phrases'
        scenes.append({'type': style, 'start': cut, 'end': b, 'phrases': rest, 'chapitre': next((x['titre'] for x in reversed(scenes) if x['type'] == 'titre'), '')})
# équilibrage : on transforme des scènes de phrases en plans avatar (en alternant) jusqu'à ≈ 50 % du temps
cible = 0.5 * T['duree']; av = lambda: sum(x['end'] - x['start'] for x in scenes if x['type'] == 'avatar')
cams, k = 'BCA', 0
for pas in (2, 1):
    cand = [x for x in scenes if x['type'] == 'phrases']
    for j, x in enumerate(cand):
        if av() >= cible: break
        if j % pas == 0 and x['type'] == 'phrases':
            x['type'] = 'avatar'; x['cam'] = cams[k % 3]; k += 1; x.pop('phrases', None); x.pop('chapitre', None)
json.dump({'episode': T['episode'], 'titre': T['titre'], 'duree': T['duree'], 'scenes': scenes}, open(out, 'w'), ensure_ascii=False, indent=1)
av = sum(x['end'] - x['start'] for x in scenes if x['type'] == 'avatar')
print('scènes', len(scenes), 'avatar %.0f s sur %.0f s (%.0f %%)' % (av, T['duree'], 100 * av / T['duree']), [x['type'] for x in scenes])
