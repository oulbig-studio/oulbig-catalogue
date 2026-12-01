"""Montage « avatar en continu » multi-caméra d'un épisode darija.
usage: montage_continu.py <dossier épisode> <voix.mp3> <carte d'ouverture> <carte de fin> <sortie.mp4>
Le dossier contient plan.json, camA/B/C.mp4 (rendus HeyGen des camX.mp3) et cartes/carteNN.png."""
import json, subprocess, sys
D, voix, ouv, fin, out = sys.argv[1:6]
P = json.load(open(f'{D}/plan.json')); FPS, END, FADE = 25, 4.0, 0.35
run = lambda a: subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *a], check=True)
enc = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-an']
parts = []
for i, r in enumerate(P['plans']):
    p = f'{D}/part{i:03d}.mp4'
    run(['-ss', str(r['offset']), '-t', str(round(r['end'] - r['start'], 3)), '-i', f"{D}/cam{r['cam']}.mp4", '-vf', f'scale=1920:1080,setsar=1,fps={FPS}', *enc, p])
    parts.append(p)
open(f'{D}/concat.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['-f', 'concat', '-safe', '0', '-i', f'{D}/concat.txt', '-c', 'copy', f'{D}/base.mp4'])
# cartes en surimpression : ouverture 3,2 s + une carte par chapitre
over = [(ouv, 0.0, 3.2)] + [(f'{D}/cartes/carte{k:02d}.png', c['start'], c['duree']) for k, c in enumerate(P['cartes'], 1)]
inp, fc, prev = ['-i', f'{D}/base.mp4'], [], '0:v'
for j, (img, s, d) in enumerate(over, 1):
    inp += ['-loop', '1', '-t', str(P['duree'] + 1), '-i', img]
    e = s + d
    fc.append(f'[{j}:v]scale=1920:1080,setsar=1,format=yuva420p,fade=t=in:st={s}:d={FADE}:alpha=1,fade=t=out:st={e - FADE}:d={FADE}:alpha=1[c{j}]')
    fc.append(f"[{prev}][c{j}]overlay=0:0:enable='between(t,{s},{e})'[v{j}]"); prev = f'v{j}'
run([*inp, '-filter_complex', ';'.join(fc), '-map', f'[{prev}]', *enc, f'{D}/habille.mp4'])
run(['-loop', '1', '-t', str(END), '-i', fin, '-vf', f'scale=1920:1080,setsar=1,fps={FPS},fade=t=in:st=0:d=0.5', *enc, f'{D}/fin.mp4'])
open(f'{D}/concat2.txt', 'w').write(f"file '{D}/habille.mp4'\nfile '{D}/fin.mp4'\n")
run(['-f', 'concat', '-safe', '0', '-i', f'{D}/concat2.txt', '-i', voix, '-filter_complex', f"[1:a]apad=pad_dur={END},afade=t=out:st={P['duree'] + END - 1.5}:d=1.5[a]",
     '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out])
print('ok', out)
