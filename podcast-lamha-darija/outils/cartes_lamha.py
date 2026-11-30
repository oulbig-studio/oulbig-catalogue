"""Modèle de carte d'ouverture « لمحة بالدارجة » (1920x1080) pour chaque épisode.
usage: cartes_lamha.py <image de fond> <dossier sortie>
Fond : photo du plateau floutée et assombrie ; titre en Noto Kufi Arabic ; numéro de l'épisode ; signature OULBIG."""
import json, glob, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont, features
assert features.check('raqm'), 'libraqm requis pour l\'arabe'
bg_path, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
ROOT = os.path.join(os.path.dirname(__file__), '..')
KUFI = '/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf'
if not os.path.exists(KUFI): KUFI = glob.glob('/usr/share/fonts/truetype/noto/NotoKufiArabic-*.ttf')[0]
LAT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
base = Image.open(bg_path).convert('RGB').resize((1920, 1080)).filter(ImageFilter.GaussianBlur(14))
shade = Image.new('RGB', (1920, 1080), (12, 22, 18)); base = Image.blend(base, shade, 0.55)
GOLD, CREAM, GREEN = (226, 177, 92), (246, 238, 222), (40, 110, 80)
def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if draw.textlength(t, font=font, direction='rtl', language='ar') <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
for f in sorted(glob.glob(f'{ROOT}/episodes/oral/EP*.json')):
    d = json.load(open(f)); n = d['episode']
    im = base.copy(); dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, 1920, 1080], outline=GOLD, width=0)
    brand = ImageFont.truetype(KUFI, 64)
    dr.text((960, 200), 'لمحة بالدارجة', font=brand, fill=GOLD, anchor='mm', direction='rtl', language='ar')
    dr.line([(860, 262), (1060, 262)], fill=GOLD, width=4)
    ep = ImageFont.truetype(KUFI, 46); num = ImageFont.truetype(LAT, 44)
    wl = dr.textlength('الحلقة', font=ep, direction='rtl', language='ar'); wn = dr.textlength(n, font=num); gap = 18
    x0 = 960 - (wl + gap + wn) / 2   # numéro à gauche, « الحلقة » à droite (lecture de droite à gauche)
    dr.text((x0, 330), n, font=num, fill=CREAM, anchor='lm')
    dr.text((x0 + wn + gap, 330), 'الحلقة', font=ep, fill=CREAM, anchor='lm', direction='rtl', language='ar')
    d['titre'] = d['titre'].replace(':', ' ـ').replace('?', '؟').replace('(', '').replace(')', '').replace('  ', ' ')
    size = 96 if len(d['titre']) < 28 else 80 if len(d['titre']) < 45 else 66
    tf = ImageFont.truetype(KUFI, size)
    lines = wrap(dr, d['titre'], tf, 1500)
    y0 = 600 - (len(lines) - 1) * size * 0.75
    for i, l in enumerate(lines):
        dr.text((960, y0 + i * size * 1.5), l, font=tf, fill=CREAM, anchor='mm', direction='rtl', language='ar')
    dr.text((960, 960), 'OULBIG', font=ImageFont.truetype(LAT, 34), fill=GOLD, anchor='mm')
    im.save(f"{out}/carte-EP{os.path.basename(f)[2:-5]}.jpg", quality=90)
print('ok')
