"""Clips verticaux 9:16 (Reels Instagram / Facebook) à partir d'un épisode final.
usage: clips.py <scenes.json> <final.mp4> <n° épisode> <dossier sortie> [nb clips=3]
Choix des extraits : l'ouverture, puis le début des parties (scènes « titre »), coupés à une fin de scène entre 35 et 60 s.
Mise en page : fond flou, vidéo 16:9 au centre, titre en haut, appel vers l'épisode complet en bas."""
import json, subprocess, sys, os, html
sc, final, num, out = sys.argv[1:5]; N = int(sys.argv[5]) if len(sys.argv) > 5 else 3
D = json.load(open(sc)); S = D['scenes']; os.makedirs(out, exist_ok=True)
nu = lambda t: ''.join(c for c in t if not ('ً' <= c <= 'ْ'))  # sans voyelles, plus lisible en grand
def fenetre(i0):
    t0 = S[i0]['start']; best = None
    for s in S[i0:]:
        d = s['end'] - t0
        if d > 60: break
        if d >= 35: best = s['end']
    return (t0, best) if best else None
import re
def accroche_de(t):  # « الجزء الأول: … » ou « الحلقة 05 — … » → la partie après le séparateur
    t = nu(t); return re.split(r'[:—]', t, 1)[-1].strip() if re.search(r'[:—]', t) else t
cands = [(0, None)] + [(i, accroche_de(s['titre'])) for i, s in enumerate(S) if s['type'] == 'titre']
cands += [(i, None) for i, s in enumerate(S) if s['type'] == 'avatar' and i > 0]  # repli si peu de parties
choisis, fin = [], -1
pas = D['duree'] / N
for cible in [k * pas for k in range(N)]:  # un extrait par tranche de l'épisode, sans chevauchement
    for i, acc in sorted(cands, key=lambda c: (abs(S[c[0]]['start'] - cible) + (0 if c[1] or c[0] == 0 else 30))):
        w = fenetre(i)
        if w and w[0] >= fin: choisis.append((i, acc)); fin = w[1]; break
cands = sorted(choisis)
titre = nu(D['titre'])
for k, (i, accroche) in enumerate(cands, 1):
    w = fenetre(i)
    if not w: continue
    t0, t1 = w; png = f'{out}/ov{k}.png'; mp4 = f'{out}/lamha-darija-ep{int(num):02d}-clip{k}.mp4'
    page = f'''<html><body style="margin:0;width:1080px;height:1920px;background:transparent;font-family:'Noto Kufi Arabic';direction:rtl;color:#fff;text-align:center">
<div style="position:absolute;top:250px;width:100%"><div style="font-size:46px;color:#f2c14e">لمحة بالدارجة · الحلقة {num}</div>
<div style="font-size:72px;font-weight:700;line-height:1.35;margin:28px 70px 0;text-shadow:0 4px 18px #000">{html.escape(titre)}</div>
{f'<div style="font-size:44px;margin:24px 80px 0;color:#e8e8e8;text-shadow:0 3px 12px #000">{html.escape(accroche)}</div>' if accroche else ''}</div>
<div style="position:absolute;top:1360px;width:100%"><div style="font-size:50px;font-weight:700;text-shadow:0 3px 12px #000">الحلقة كاملة على يوتيوب</div>
<div style="display:inline-block;margin-top:26px;padding:14px 46px;border-radius:50px;background:#c4302b;font-family:sans-serif;font-size:46px;font-weight:700;direction:ltr">▶ @oulbig</div></div></body></html>'''
    open(f'{out}/ov{k}.html', 'w').write(page)
    subprocess.run(['node', os.path.join(os.path.dirname(__file__), 'shot.js'), f'{out}/ov{k}.html', png], check=True)
    d = round(t1 - t0, 3)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t0), '-t', str(d), '-i', final, '-i', png, '-filter_complex',
        '[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];'
        '[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2[v];[v][1:v]overlay=0:0,format=yuv420p[o];'
        f'[0:a]afade=t=in:d=0.3,afade=t=out:st={d - 0.6}:d=0.6[au]',
        '-map', '[o]', '-map', '[au]', '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-profile:v', 'high',
        '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', mp4], check=True)
    print('clip', k, round(t0, 2), '→', round(t1, 2), f'({d:.1f} s)', accroche or 'ouverture', mp4)
