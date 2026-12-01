"""Cartes de chapitre « لمحة بالدارجة » (1920x1080) à partir de plan.json (méthode avatar en continu).
usage: cartes_chapitres.py <image de fond> <dossier épisode contenant plan.json>  -> cartes/carteNN.png"""
import json, os, sys, re, glob
from PIL import Image, ImageDraw, ImageFilter, ImageFont
bg, d = sys.argv[1], sys.argv[2]
P = json.load(open(f'{d}/plan.json')); os.makedirs(f'{d}/cartes', exist_ok=True)
KUFI = (glob.glob('/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf') or glob.glob('/usr/share/fonts/truetype/noto/NotoKufiArabic-*.ttf'))[0]
base = Image.open(bg).convert('RGB').resize((1920, 1080)).filter(ImageFilter.GaussianBlur(16))
base = Image.blend(base, Image.new('RGB', (1920, 1080), (12, 22, 18)), 0.6)
GOLD, CREAM = (226, 177, 92), (246, 238, 222)
def clean(t): return re.sub(r'\s+', ' ', t.replace('—', ' ـ ').replace('–', ' ـ ').replace(':', ' ـ').replace('?', '؟').replace('(', '').replace(')', '').replace('"', '').replace('«', '').replace('»', '')).strip()
def wrap(dr, text, font, width):
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if dr.textlength(t, font=font, direction='rtl', language='ar') <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + ([cur] if cur else [])
for i, c in enumerate(P['cartes'], 1):
    im = base.copy(); dr = ImageDraw.Draw(im)
    dr.text((960, 250), 'لمحة بالدارجة', font=ImageFont.truetype(KUFI, 44), fill=GOLD, anchor='mm', direction='rtl', language='ar')
    t = clean(c['titre']); size = 92 if len(t) < 30 else 76 if len(t) < 50 else 62
    f = ImageFont.truetype(KUFI, size); lines = wrap(dr, t, f, 1600)
    y0 = 560 - (len(lines) - 1) * size * 0.75
    for k, l in enumerate(lines): dr.text((960, y0 + k * size * 1.5), l, font=f, fill=CREAM, anchor='mm', direction='rtl', language='ar')
    dr.line([(880, 820), (1040, 820)], fill=GOLD, width=4)
    im.save(f'{d}/cartes/carte{i:02d}.png')
print(P['episode'], len(P['cartes']), 'cartes')
