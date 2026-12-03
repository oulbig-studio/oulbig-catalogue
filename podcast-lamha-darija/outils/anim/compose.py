"""Assemble la vidéo finale : plans avatar (rendus HeyGen) + scènes animées (vidéo animée) + ouverture transparente + voix.
usage: compose.py <scenes.json> <anim.mp4> <dossier camX.mp4> <ouverture PNG> <voix.mp3> <sortie.mp4>"""
import json, subprocess, sys
sc, anim, cams, ov, voix, out = sys.argv[1:7]; D = json.load(open(sc)); FPS = 25
run = lambda a: subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *a], check=True)
enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-an']
import numpy as np
def pcm(f, ss, t):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(max(0, ss)), '-t', str(t), '-i', f, '-f', 'f32le', '-ac', '1', '-ar', '8000', '-'], capture_output=True).stdout
    return np.abs(np.frombuffer(r, np.float32))
def caler(cam, start, dur, attendu):
    # retrouve la position exacte de la tranche de voix [start, start+dur] dans l'audio du rendu HeyGen
    ref = pcm(voix, start, min(dur, 8)); lo = max(0, attendu - 4); win = pcm(cam, lo, min(dur, 8) + 8)
    if len(ref) < 800 or len(win) <= len(ref): return attendu
    c = np.correlate(win - win.mean(), ref - ref.mean(), 'valid'); return round(lo + np.argmax(c) / 8000, 3)
parts = []; scenes = D['scenes'] + [{'type': 'fin', 'start': D['duree'], 'end': D['duree'] + 4}]
for i, s in enumerate(scenes):
    # bornes calées sur la grille d'images : chaque plan a un nombre exact d'images, aucune dérive cumulée
    p = f'{cams}/seg{i:03d}.mp4'; f0, f1 = round(s['start'] * FPS), round(s['end'] * FPS); n = f1 - f0; d = round(n / FPS, 3)
    if s['type'] == 'avatar':
        off = round(caler(f"{cams}/cam{s['cam']}.mp4", s['start'], d, s['offset']) + f0 / FPS - s['start'], 3); print('plan', i, s['cam'], 'prévu', s['offset'], 'calé', off)
        run(['-ss', str(off), '-i', f"{cams}/cam{s['cam']}.mp4", '-vf', f'scale=1920:1080,setsar=1,fps={FPS},tpad=stop_mode=clone:stop_duration=5', '-frames:v', str(n), *enc, p])
    else:
        run(['-ss', str(round(f0 / FPS, 3)), '-i', anim, '-vf', f'fps={FPS},tpad=stop_mode=clone:stop_duration=5', '-frames:v', str(n), *enc, p])
    parts.append(p)
open(f'{cams}/concat.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['-f', 'concat', '-safe', '0', '-i', f'{cams}/concat.txt', '-framerate', str(FPS), '-i', f'{ov}/o%03d.png', '-i', voix,
     '-filter_complex', f"[0:v][1:v]overlay=0:0:eof_action=pass[v];[2:a]apad=pad_dur=4,afade=t=out:st={D['duree'] + 2.5}:d=1.5[a]",
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out])
print('ok', out)
