"""Audio par caméra pour les scènes avatar d'un montage animé.
usage: cams.py <scenes.json> <voix.mp3> <dossier>  -> camA/B/C.mp3 et offsets ajoutés dans scenes.json"""
import json, subprocess, sys
sc, voix, out = sys.argv[1:4]; D = json.load(open(sc)); off = {}
for s in D['scenes']:
    if s['type'] == 'avatar':
        s['offset'] = round(off.get(s['cam'], 0.0), 3); off[s['cam']] = off.get(s['cam'], 0.0) + s['end'] - s['start']
json.dump(D, open(sc, 'w'), ensure_ascii=False, indent=1)
for c in sorted(off):
    sl = [s for s in D['scenes'] if s['type'] == 'avatar' and s['cam'] == c]
    fc = ''.join(f"[0:a]atrim={s['start']}:{s['end']},asetpts=PTS-STARTPTS[a{i}];" for i, s in enumerate(sl)) + ''.join(f'[a{i}]' for i in range(len(sl))) + f'concat=n={len(sl)}:v=0:a=1[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', voix, '-filter_complex', fc, '-map', '[o]', '-b:a', '128k', f'{out}/cam{c}.mp3'], check=True)
print({c: round(v, 1) for c, v in off.items()}, 'total', round(sum(off.values()), 1), 's')
