"""Range les audios par langue et par titre d'épisode, avec étiquettes ID3, en vue de publication.
usage: publication.py <dossier audios fr/en (Drive)> <dossier voix darija> <specs> <sortie>"""
import csv, json, os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'))
from saison import EP
SRC, VOIX, SPECS, OUT = sys.argv[1:5]
T = {n: (fr, en, ar) for n, src, fr, en, ar in EP}
ORAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'episodes', 'oral')
for n in list(T):
    fr, en, ar = T[n]
    if not ar:
        f = f"{ORAL}/EP{n.zfill(2) if n.isdigit() else n.replace('.', '-')}.json"
        if os.path.exists(f): ar = json.load(open(f))['titre']
    T[n] = (fr, en, ar)
safe = lambda s: re.sub(r'\s+', ' ', re.sub(r'[\\/:*?"<>|]', ' ', s)).strip().rstrip('.')
dur = lambda p: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
# résumés (phrase d'accroche) tirés des descriptions YouTube : darija, FR, EN par épisode
hooks, cur = {}, None
for b in json.load(open(f'{SPECS}/descriptions-youtube-1-36.json'))['blocks']:
    if 'h1' in b and b['h1'].startswith('Épisode '): cur = b['h1'].split(' ', 1)[1]; hooks[cur] = []
    elif cur and 'box' in b and len(b['box']) > 3: hooks[cur].append(b['box'][0])
SERIES = {'fr': ("L'Étincelle", 'fra', 'Ralfy'), 'en': ('The Spark', 'eng', 'OULBIG'), 'dar': ('لمحة بالدارجة', 'ara', 'Ashraf')}
rows = []
def put(lang, n, src, title, suffix=''):
    serie, code, voix = SERIES[lang]
    num = n.zfill(2) if n.isdigit() else n.zfill(3)
    name = safe(f"{serie} - EP{num}{suffix} - {title}") + '.mp3'
    d = f"{OUT}/{ {'fr': '1 - Francais (L Etincelle)', 'en': '2 - English (The Spark)', 'dar': '3 - Darija (Lamha)'}[lang] }"
    os.makedirs(d, exist_ok=True)
    tr = re.sub(r'\D', '', n.split('.')[0]) or '0'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:a', '-c', 'copy', '-id3v2_version', '3',
                    '-metadata', f'title=EP{num}{suffix} — {title}', '-metadata', 'artist=OULBIG', '-metadata', f'album={serie}',
                    '-metadata', f'track={tr}', '-metadata', 'genre=Podcast', '-metadata', f'language={code}', f'{d}/{name}'], check=True)
    h = hooks.get(n, ['', '', ''])
    rows.append({'langue': serie, 'episode': f'EP{num}{suffix}', 'titre': title, 'fichier': name, 'duree_min': round(dur(src) / 60, 1),
                 'voix': ('Ash' if '(voix Ash)' in title else voix), 'resume': ({'dar': h[0], 'fr': h[1], 'en': h[2]}[lang] if len(h) == 3 and not suffix else '')})
# --- français et anglais (fichiers du Drive)
for lang in ('fr', 'en'):
    for f in sorted(os.listdir(f'{SRC}/{lang}')):
        m = re.search(r'(?:EP|EPISODE|ÉPISODE|Episode)[ _]*0?(\d+B?)', f, re.I)
        if not m: print('ignoré', f); continue
        n = m.group(1).upper(); fr, en, ar = T[n]
        title, suffix = (fr if lang == 'fr' else en), ''
        if n == '1':
            if 'Leadership' in f: title, suffix = "Les clés du leadership et du succès authentique (voix " + ('Ash' if 'Ash' in f else 'Ralfy') + ')', ' bonus ' + ('A' if 'Ash' in f else 'B')
            elif 'rewarding' in f: title, suffix = '10 Ways to Be the Most Rewarding and Interesting Person', ' bonus'
        put(lang, n, f'{SRC}/{lang}/{f}', title, suffix)
# --- darija : meilleure version disponible de chaque épisode
for f in sorted(os.listdir(VOIX)):
    m = re.match(r'EP(\d+B?)(-v2)?-voix-Ashraf\.mp3$', f)
    if not m: continue
    n = m.group(1).lstrip('0') or '0'
    if not m.group(2) and os.path.exists(f'{VOIX}/EP{m.group(1)}-v2-voix-Ashraf.mp3'): continue
    src = f'{VOIX}/{f}'
    refait = f'{VOIX}/../voix-refait/EP{m.group(1)}-voix-Ashraf.mp3'
    if os.path.exists(refait): src = refait
    put('dar', n, src, T[n][2])
for f in sorted(os.listdir(f'{VOIX}/../voix-refait')):
    m = re.match(r'EP(\d+B?(?:-\d)?)-voix-Ashraf\.mp3$', f)  # EP33-1 → partie 33.1
    if m and not os.path.exists(f'{VOIX}/{f}'): n = m.group(1).lstrip('0').replace('-', '.'); put('dar', n, f'{VOIX}/../voix-refait/{f}', T[n][2])
key = lambda r: (r['langue'], [int(x) if x.isdigit() else x for x in re.findall(r'\d+|\D+', r['episode'])])
rows.sort(key=key)
with open(f'{OUT}/catalogue-publication.csv', 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(rows, open(f'{OUT}/catalogue-publication.json', 'w'), ensure_ascii=False, indent=1)
import collections; print(collections.Counter(r['langue'] for r in rows), round(sum(r['duree_min'] for r in rows) / 60, 1), 'h')
