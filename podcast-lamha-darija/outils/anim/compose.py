"""Assemble la vidéo finale : plans avatar (rendus HeyGen) + scènes animées (vidéo animée) + ouverture transparente + voix.
usage: compose.py <scenes.json> <anim.mp4> <dossier camX.mp4> <ouverture PNG> <voix.mp3> <sortie.mp4>"""
import json, subprocess, sys
sc, anim, cams, ov, voix, out = sys.argv[1:7]; D = json.load(open(sc)); FPS = 25
run = lambda a: subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *a], check=True)
enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-an']
parts = []; scenes = D['scenes'] + [{'type': 'fin', 'start': D['duree'], 'end': D['duree'] + 4}]
for i, s in enumerate(scenes):
    p = f'{cams}/seg{i:03d}.mp4'; d = round(s['end'] - s['start'], 3)
    if s['type'] == 'avatar':
        run(['-ss', str(s['offset']), '-t', str(d), '-i', f"{cams}/cam{s['cam']}.mp4", '-vf', f'scale=1920:1080,setsar=1,fps={FPS}', *enc, p])
    else:
        run(['-ss', str(s['start']), '-t', str(d), '-i', anim, '-vf', f'fps={FPS}', *enc, p])
    parts.append(p)
open(f'{cams}/concat.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['-f', 'concat', '-safe', '0', '-i', f'{cams}/concat.txt', '-framerate', str(FPS), '-i', f'{ov}/o%03d.png', '-i', voix,
     '-filter_complex', f"[0:v][1:v]overlay=0:0:eof_action=pass[v];[2:a]apad=pad_dur=4,afade=t=out:st={D['duree'] + 2.5}:d=1.5[a]",
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out])
print('ok', out)
