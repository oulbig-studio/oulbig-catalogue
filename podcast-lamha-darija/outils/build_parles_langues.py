"""Scripts parlés (balises Eleven v3, plans avatar / faceless) en français, anglais, arabe classique et espagnol,
à partir des sections correspondantes des fichiers Word. usage: build_parles_langues.py <drive-words> <specs> [épisodes...]"""
import json, os, re, sys
__file__ = os.path.abspath(__file__)
W, OUTSPEC = sys.argv[1], sys.argv[2]
ONLY = sys.argv[3:] or ['28', '29', '30', '31', '32', '33', '33.1', '33.2', '33.3', '34', '35', '36']
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'data'))
from saison import EP
H = re.compile(r'[ً-ْٰ]')
plain = lambda s: H.sub('', s)
DAR = re.compile(r'^(🇲🇦 )?(الدَّارِجَة|الدارجة|دارجة|دَارِجَة)[^\n]{0,40}(لمحة|لَمْحَة)|^لمحة — الدارجة المغربية$')
def sections(name):
    L = [l.rstrip() for l in open(f'{W}/md/{name}.txt', encoding='utf-8').read().split('\n')]
    marks = []
    yt = [i for i, l in enumerate(L) if l.strip().startswith(('عَنَاوِينُ يُوتْيُوب', 'عناوين يوتيوب'))]
    for i, l in enumerate(L):
        s = l.strip(' |')
        if re.match(r'^(🇫🇷 )?(FRANÇAIS|Français)( ·| —| *$)', s) and len(s) < 40: marks.append(('fr', i))
        elif re.match(r'^(🇬🇧 )?(ENGLISH|English)( ·| —| *$)', s) and len(s) < 40: marks.append(('en', i))
        elif re.match(r'^(🇪🇸 )?(ESPAÑOL|Español)( ·| —| *$)', s) and len(s) < 40: marks.append(('es', i))
        elif re.match(r'^(🇸🇦 )?(العربية|عربي —|لمحة — العربية)', s) and len(s) < 40: marks.append(('ar', i))
        elif DAR.search(s): marks.append(('dar', i))
        elif re.match(r'^(Reel —|Scripts Reels|Statut :)', s): marks.append(('stop', i))
    if not any(m[0] == 'ar' for m in marks) and len(yt) >= 2: marks += [('ar', yt[0]), ('dar', yt[1])]
    marks.sort(key=lambda m: m[1])
    out = {}
    for j, (lg, i) in enumerate(marks):
        if lg in out or lg in ('stop', 'dar'): continue
        end = marks[j + 1][1] if j + 1 < len(marks) else len(L)
        out[lg] = [x.strip() for x in L[i + 1:end] if x.strip()]
    return out
DROP = re.compile(r'^(\||\+-|★|○|TITRES YOUTUBE|TÍTULOS YOUTUBE|YOUTUBE TITLES|SCRIPT ·|عَنَاوِينُ يُوتْيُوب|عناوين يوتيوب|السِّكْرِيبْت|السكريبت)')
BYE = re.compile(r"^(C'était L'Étincelle|That was The Spark|Esto fue La Chispa|كانت هذه|كَانَتْ هَذِهِ|كانت هادي|À la prochaine|Until next time|Hasta la próxima)", re.I)
STRUCT = re.compile(r"^(Program Introduction|Programa|Introduction du programme|Introducción del programa|Introduction|Introducción|Intro|Ouverture|Opening|Apertura|Récap|Recap|Resumen|Rappel|Dans l'épisode précédent|In the previous episode|En el episodio anterior|Clôture|Closing|Cierre|Conclusion|مقدمة|مقدّمة|المقدمة|ملخص|ملخّص|تذكير|الافتتاح|الاِفْتِتَاحُ|في الحلقة الماضية|الختام|الخِتَامُ)", re.I)
def blocks_of(lines):
    blocks, cur = [], [None, []]
    for l in lines:
        if DROP.match(l): continue
        l = l.replace('§§ ', '').replace('▸ ', '').strip()
        if re.match(r'^[-•·]\s+', l): l = '— ' + re.sub(r'^[-•·]\s+', '', l)
        head = (len(l) < 70 and not re.search(r'[.?!؟:،…»"\)]$', l) and not l.startswith('— ')) or re.match(r'^\[.*\]$', l)
        if head:
            if cur[0] is not None or cur[1]: blocks.append(tuple(cur))
            cur = [l.strip('[]'), []]
        else: cur[1].append(l)
    if cur[0] is not None or cur[1]: blocks.append(tuple(cur))
    if blocks and blocks[-1][1] and BYE.match(plain(blocks[-1][1][-1])):
        h, ps = blocks[-1]; blocks[-1] = (h, ps[:-1])
    return [b for b in blocks if b[0] or b[1]]
OUTRO = {'fr': "[warm] Si l'épisode t'a plu, laisse un j'aime, abonne-toi, et dis-moi en commentaire ce que tu vas appliquer. [whispers] On se retrouve au prochain épisode de L'Étincelle.",
         'en': "[warm] If you enjoyed this episode, hit like, subscribe, and tell me in the comments what you'll put into practice. [whispers] See you in the next episode of The Spark.",
         'es': "[warm] Si te gustó el episodio, dale a me gusta, suscríbete y cuéntame en los comentarios qué vas a aplicar. [whispers] Nos vemos en el próximo episodio de La Chispa.",
         'ar': "[warm] إن أعجبتك الحلقة، فاضغط على زرّ الإعجاب، واشترك في القناة، وأخبرنا في التعليقات بما ستطبّقه. [whispers] نلتقي في الحلقة القادمة من «لمحة»."}
HELLO = re.compile(r'^(Bienvenue|Welcome|Bienvenid|مرحب|أهلا|أهلًا|أَهْلًا)', re.I)
def oralize(blocks, lg):
    segs, cams, k, first, nb = [], 'BCA', 0, True, len(blocks)
    for bi, (h, ps) in enumerate(blocks):
        struct = h is None or STRUCT.match(plain(h)) is not None
        if h and not struct: segs.append({'plan': 'faceless', 'titre': h, 'texte': h.rstrip('.') + '.'})
        for pi, p in enumerate(ps):
            t = re.sub(r'([?؟])\s+(?=\S)', r'\1 [pause] ', p)
            if first: t = ('[whispers] ' if HELLO.match(plain(t)) else '[warm] ') + t; first = False
            elif pi == 0: t = '[warm] ' + t
            if bi == nb - 1 and pi == len(ps) - 1: t = '[softly] ' + t.replace('[warm] ', '', 1)
            if bi == 0 or pi == 0 or bi == nb - 1:
                cam = 'A' if bi in (0, nb - 1) else cams[k % 3]
                if pi == 0 and 0 < bi < nb - 1: k += 1
                segs.append({'plan': 'avatar', 'angle': cam, 'texte': t})
            else: segs.append({'plan': 'faceless', 'titre': h or '', 'broll': True, 'texte': t})
    segs.append({'plan': 'avatar', 'angle': 'A', 'texte': OUTRO[lg]})
    for i, s in enumerate(segs): s['id'] = f'{i:02d}'
    return segs
NAMES = {'fr': ('Français', "L'Étincelle"), 'en': ('English', 'The Spark'), 'ar': ('العربية الفصحى', 'لمحة'), 'es': ('Español', 'La Chispa')}
LBL = {'fr': ('AVATAR · caméra', 'FACELESS · carte titre', 'FACELESS · image b-roll'), 'en': ('AVATAR · camera', 'FACELESS · title card', 'FACELESS · b-roll image'),
       'es': ('AVATAR · cámara', 'FACELESS · tarjeta de título', 'FACELESS · imagen b-roll'), 'ar': ('AVATAR · caméra', 'FACELESS · carte titre', 'FACELESS · image b-roll')}
ROOT = os.path.join(os.path.dirname(__file__), '..'); os.makedirs(f'{ROOT}/episodes/oral-langues', exist_ok=True)
docs = {lg: [] for lg in NAMES}
for n, src, fr, en, ar in EP:
    if n not in ONLY: continue
    sec = sections(src)
    for lg in NAMES:
        lines = sec.get(lg, [])
        if not lines: print('manque', n, lg); continue
        bl = blocks_of(lines); segs = oralize(bl, lg)
        json.dump({'episode': n, 'langue': lg, 'segments': segs}, open(f"{ROOT}/episodes/oral-langues/EP{n.replace('.', '-')}-{lg}.json", 'w'), ensure_ascii=False, indent=1)
        title = {'fr': fr, 'en': en}.get(lg) or next((re.split(r'\s*[—:–]\s*', h, maxsplit=1)[-1] for h, _ in bl if h and re.match(r'^(Episodio|Épisode|Episode|الحلقة|الحَلْقَة)\s*\d', plain(h))), '')
        lab = LBL[lg]
        o = [{'pagebreak': True}, {'h1': f"{'Épisode' if lg in ('fr', 'ar') else 'Episode' if lg == 'en' else 'Episodio'} {n}" + (f' — {title}' if title else '')}]
        for s in segs:
            o.append({'label': f"{lab[0]} {s['angle']}" if s['plan'] == 'avatar' else (f"{lab[2]} ({s['titre']})" if s.get('broll') else f"{lab[1]} « {s['titre']} »")})
            o.append({'box': [s['texte']], 'size': 22})
        docs[lg] += o
        print(n, lg, len(segs), sum(len(s['texte']) for s in segs))
SUB = {'fr': "Version à lire ou à envoyer à ElevenLabs (Eleven v3), découpée en plans avatar et faceless. Les balises [warm], [pause], [softly], [whispers] ne sont pas prononcées.",
       'en': 'Version to read or send to ElevenLabs (Eleven v3), split into avatar and faceless shots. Tags such as [warm], [pause], [softly] and [whispers] are not spoken.',
       'es': 'Versión para leer o enviar a ElevenLabs (Eleven v3), dividida en planos de avatar y sin rostro. Las etiquetas [warm], [pause], [softly] y [whispers] no se pronuncian.',
       'ar': 'نسخة للقراءة أو للإرسال إلى ElevenLabs (Eleven v3)، مقسّمة إلى لقطات الأفاتار ولقطات بدون وجه. الوسوم مثل [warm] و[pause] لا تُنطق.'}
TIT = {'fr': "L'Étincelle — Scripts parlés, épisodes 28 à 36", 'en': 'The Spark — Spoken scripts, episodes 28 to 36', 'es': 'La Chispa — Guiones hablados, episodios 28 a 36', 'ar': 'لمحة (العربية الفصحى) — النصوص المنطوقة، الحلقات 28 إلى 36'}
for lg in NAMES:
    json.dump({'title': TIT[lg], 'subtitle': SUB[lg], 'footer': f'OULBIG · {NAMES[lg][1]} · 28–36', 'blocks': docs[lg]}, open(f'{OUTSPEC}/scripts-parles-28-36-{lg}.json', 'w'), ensure_ascii=False)
