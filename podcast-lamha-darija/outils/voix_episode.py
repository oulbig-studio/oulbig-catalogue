"""Génère la voix darija d'un épisode (ElevenLabs, Eleven v3, voix Ashraf) segment par segment.
usage: voix_episode.py episodes/oral/EPxx.json <dossier sortie>
Sortie : <dossier>/EPxx/segNN.mp3, EPxx-voix-Ashraf.mp3 (segments + 0,35 s de silence), EPxx-timeline.json
La clé API est injectée par le proxy de l'environnement (en-tête xi-api-key)."""
import json, os, subprocess, sys, time, urllib.request
src, out = sys.argv[1], sys.argv[2]
STABLE = '--stable' in sys.argv
FUSION = STABLE or '--fusion' in sys.argv  # titres courts fusionnés avec le paragraphe suivant  # stabilité 0,5 + graine fixe + titres fusionnés avec le paragraphe suivant
d = json.load(open(src)); ep = os.path.basename(src)[:-5]
if '--stable' in sys.argv: ep = ep + '-v2'
os.makedirs(f'{out}/{ep}', exist_ok=True)
V = dict(d['voix'])
if STABLE: V['stability'] = 0.5
if FUSION:
    merged, carry = [], None
    for s in d['segments']:
        if s['plan'] == 'faceless' and not s.get('broll') and len(s['texte']) < 80:
            carry = s; continue
        s = dict(s)
        if carry: s['carte'] = carry.get('titre'); s['texte'] = carry['texte'] + ' [pause] ' + s['texte']; carry = None
        merged.append(s)
    if carry: merged.append(carry)
    d['segments'] = merged
def tts(text, path):
    body = json.dumps({'text': text, 'model_id': V['model'], 'voice_settings': {'stability': V['stability'], 'similarity_boost': 0.8}, **({'seed': 20261202} if STABLE else {})}).encode()
    for attempt in range(4):
        try:
            req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{V['voice_id']}?output_format=mp3_44100_128",
                                         data=body, headers={'Content-Type': 'application/json', 'xi-api-key': 'proxy'})
            open(path, 'wb').write(urllib.request.urlopen(req, timeout=180).read()); return
        except Exception as e:
            print('retry', path, e, flush=True); time.sleep(5 * (attempt + 1))
    raise SystemExit('échec ' + path)
dur = lambda p: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).decode())
tl, t, files = [], 0.0, []
sil = f'{out}/{ep}/sil.mp3'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', '0.35', '-b:a', '128k', sil], check=True)
for s in d['segments']:
    p = f"{out}/{ep}/seg{s['id']}.mp3"
    if not os.path.exists(p) or os.path.getsize(p) < 1000: tts(s['texte'], p)
    dd = dur(p); tl.append({**{k: s.get(k) for k in ('id', 'plan', 'angle', 'titre', 'broll', 'carte')}, 'start': round(t, 2), 'end': round(t + dd, 2)})
    t += dd + 0.35; files += [p, sil]
    print(ep, s['id'], round(dd, 1), flush=True)
open(f'{out}/{ep}/list.txt', 'w').write(''.join(f"file '{f}'\n" for f in files[:-1]))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{out}/{ep}/list.txt', '-ar', '44100', '-ac', '1', '-b:a', '128k', f'{out}/{ep}-voix-Ashraf.mp3'], check=True)
json.dump({'episode': d['episode'], 'titre': d['titre'], 'duree': round(t - 0.35, 2), 'segments': tl}, open(f'{out}/{ep}-timeline.json', 'w'), ensure_ascii=False, indent=1)
print('ok', ep, round(t, 1), 's')
