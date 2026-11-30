"""Construit, à partir des fichiers Word (sections darija, FR, EN) :
 - episodes/darija/EPxx.txt        texte darija nettoyé (référence)
 - episodes/oral/EPxx.json         script parlé (segments avatar/faceless, angle, balises Eleven v3)
 - specs JSON pour les documents Word/PDF (scripts, scripts parlés, descriptions YouTube)
usage: build_saison.py <dossier drive-words> <dossier sortie specs>
"""
import json, os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'data'))
from saison import EP
W, OUTSPEC = sys.argv[1], sys.argv[2]
ROOT = os.path.join(os.path.dirname(__file__), '..')
os.makedirs(f'{ROOT}/episodes/darija', exist_ok=True); os.makedirs(f'{ROOT}/episodes/oral', exist_ok=True)
GUM = 'https://oulbig.gumroad.com/'
SP = {'dar': 'https://open.spotify.com/playlist/0jFFKIkwXRTIQhL2chEIfa?si=HGwQaBc6R9GeS4ZisPiw9A',
      'fr': 'https://open.spotify.com/playlist/5x4VjPlgQC6ZQ4I9mCIUgp?si=9S9upHXzR6a752I2t-X42g',
      'en': 'https://open.spotify.com/playlist/4thC6DbYpB9sKkuwzrcBlT?si=fIxuCW5pRG2PdpyNt1Ns1A'}
HT = {'dar': '#لمحة_بالدارجة #الدارجة_المغربية #تطوير_الذات #بودكاست #تحفيز #OULBIG',
      'fr': '#LEtincelle #DeveloppementPersonnel #Motivation #PodcastFrancais #Leadership #OULBIG',
      'en': '#TheSpark #PersonalDevelopment #Motivation #SelfImprovement #Leadership #Podcast #OULBIG'}
STRUCT = re.compile(r'^(🇲🇦|شارة البرنامج|تقديم|تلخيص|لمحة — الدارجة|ملخص|مقدّمة|مقدمة|مُقَدِّمَة|المقدمة|ملخّص|ملخص|مُلَخَّصْ|تذكير|البْدَايَة|البداية|فْالحَلْقَة اللِّي فَاتَتْ|الخْتَامْ|الختام|مقدّمة البرنامج|مقدمة البرنامج|تذكير بالحلقة|المقدمة — لمحة)')
HARAKAT = re.compile(r'[ً-ْٰ]')

def plain(s): return HARAKAT.sub('', s)

def load_darija(src):
    if src == 'ep03.json':
        d = json.load(open(f'{ROOT}/episodes/ep03.json'))
        out = ['مقدّمة']
        for s in d['segments']:
            t = re.sub(r'\[[a-z ]+\]\s*', '', s['texte']).strip()
            if s['plan'] == 'faceless': out.append(s['titre'].split('—')[-1].strip())
            else: out.append(t)
        return out
    return [l.strip() for l in open(f'{W}/darija/{src}.txt', encoding='utf-8').read().split('\n') if l.strip()]

def clean(lines):
    """-> (titres_youtube, [(heading|None, [paragraphs])])"""
    yt, blocks, cur = [], [], [None, []]
    for l in lines[1:] if re.search(r'(لمحة|لَمْحَة)\s*$', lines[0]) else lines:
        l = l.replace('§§ ', '').replace('▸ ', '').strip()
        if l.startswith(('★', '○')): yt.append(l.lstrip('★○ ').strip()); continue
        if re.match(r'^(عَنَاوِينُ يُوتْيُوب|عناوين يوتيوب|السِّكْرِيبْت|السكريبت)', l): continue
        if re.match(r'^[-•·]\s+', l): l = '— ' + re.sub(r'^[-•·]\s+', '', l)
        is_head = (len(l) < 70 and not re.search(r'[.؟?!:،…»"\)]$', l) and not l.startswith('— ')) or re.match(r'^\[.*\]$', l)
        if is_head:
            if cur[0] is not None or cur[1]: blocks.append(tuple(cur))
            cur = [l.strip('[]'), []]
        else: cur[1].append(l)
    if cur[0] is not None or cur[1]: blocks.append(tuple(cur))
    # marque : l'émission darija s'appelle «لمحة» (certains fichiers disent «الشرارة»)
    fix = lambda t: re.sub(r'(فِي |في |ف)(الشَّرَارَة|الشرارة)', r'\1«لَمْحَة»', t)
    blocks = [((None if h and re.search(r'(الشَّرَارَة|الشرارة)\s*-{2,}', h) else (fix(h) if h else h)), [fix(p) for p in ps]) for i, (h, ps) in enumerate(blocks)]
    # au revoir du fichier remplacé par l'outro standard
    if blocks and blocks[-1][1] and len(blocks[-1][1][-1]) < 80 and re.search(r'(نتلاقاو|تلاقاو|بسلامة|À la prochaine)', plain(blocks[-1][1][-1])):
        h, ps = blocks[-1]; blocks[-1] = (h, ps[:-1])
        if not blocks[-1][1] and not h: blocks.pop()
    return yt, blocks

def title_from(blocks, fallback):
    for h, _ in blocks:
        if h and re.match(r'^(الحلقة|الحَلْقَة|الْحَلْقَة)\s*\d', plain(h)):
            return re.split(r'\s*[—:–-]\s*', h, maxsplit=1)[-1].strip()
    return fallback

OUTRO = "[warm] إلا عجباتك الحلقة، دير j'aime، تابع القناة، وكتب لينا فالكومنتير شنو اللي غادي تطبق من هاد الحلقة. [whispers] تلاقاو فالحلقة الجاية من «لمحة بالدارجة»... بسلامة."
def oralize(blocks):
    segs, cams, k, first = [], 'BCA', 0, True
    nb = len(blocks)
    for bi, (h, paras) in enumerate(blocks):
        structural = h is None or STRUCT.match(plain(h)) is not None
        ep_title = h is not None and re.match(r'^(الحلقة|الحَلْقَة|الْحَلْقَة)\s*\d', plain(h))
        if h and not structural:
            segs.append({'plan': 'faceless', 'titre': h, 'texte': (h.replace('—', '...') + '.') if not ep_title else h.replace('—', ':') + '.'})
        for pi, p in enumerate(paras):
            t = p
            t = re.sub(r'([؟?])\s+(?=\S)', r'\1 [pause] ', t)
            if first: t = '[whispers] ' + t if re.match(r'^(مرحبا|مَرْحْبَا|مرحبا بيكم)', plain(t)) else '[warm] ' + t; first = False
            elif pi == 0: t = '[warm] ' + t
            last = bi == nb - 1 and pi == len(paras) - 1
            if last: t = '[softly] ' + t
            if bi == 0 or pi == 0 or bi == nb - 1:
                cam = 'A' if bi == 0 or bi == nb - 1 else cams[k % 3]
                if pi == 0 and 0 < bi < nb - 1: k += 1
                segs.append({'plan': 'avatar', 'angle': cam, 'texte': t})
            else:
                segs.append({'plan': 'faceless', 'titre': h or '', 'broll': True, 'texte': t})
    segs.append({'plan': 'avatar', 'angle': 'A', 'texte': OUTRO})
    for i, s in enumerate(segs): s['id'] = f'{i:02d}'
    return segs

def lang_sections(name):
    p = f'{W}/md/{name}.txt'
    if not os.path.exists(p): return {}
    L = open(p, encoding='utf-8').read().split('\n')
    marks = []
    for i, l in enumerate(L):
        s = l.strip(' |')
        if re.match(r'^(🇫🇷 )?(FRANÇAIS|Français)( ·| —| *$)', s) and len(s) < 40: marks.append(('fr', i))
        elif re.match(r'^(🇬🇧 )?(ENGLISH|English)( ·| —| *$)', s) and len(s) < 40: marks.append(('en', i))
        elif re.match(r'^(🇪🇸 )?(ESPAÑOL|Español)', s) and len(s) < 40: marks.append(('es', i))
        elif re.match(r'^(🇸🇦|العربية|عربي —|لمحة — العربية)', s) and len(s) < 40: marks.append(('ar', i))
    out = {}
    for j, (lg, i) in enumerate(marks):
        if lg in out: continue
        end = marks[j + 1][1] if j + 1 < len(marks) else len(L)
        out[lg] = [x.strip() for x in L[i + 1:end] if x.strip()]
    return out

SKIP = re.compile(r'^(Bienvenue|Welcome|Je suis|I\'m|I am|Dans (le|l\')|In (the|our) (last|previous)|Last (time|episode)|Rappel|Recap|Aujourd|Today|C\'était|That was|مرحبا|مَرْحْبَا|أنا|أَنَا|فـ? ?الحلقة اللي فاتت|فالحلقة|المَرَّة اللِّي فَاتَتْ|في الحلقة|فِي الْحَلْقَة|ف الحلقة|اليوم|لْيُومْ)', re.I)
def hook(lines, n=2, maxc=330):
    for l in lines:
        t = l.strip('| ').strip()
        if len(t) < 140 or re.match(r'^\d+\s*[—–-]', t) or SKIP.match(plain(t)) or t.startswith(('★', '○', '§', '▸', '+')): continue
        sents = re.split(r'(?<=[.?!؟])\s+', t)
        out = ''
        for s in sents[:n]:
            if len(out) + len(s) > maxc and out: break
            out += (' ' if out else '') + s
        return out
    return ''

def fmt_min(chars): m = chars / 17 / 60; return f'≈ {m:.0f} min' if m >= 1 else '< 1 min'

scripts, orals, descs, index = [], [], [], []
for n, src, fr, en, ar_override in EP:
    lines = load_darija(src)
    yt, blocks = clean(lines)
    ar = ar_override or title_from(blocks, '')
    text_len = sum(len(p) for _, ps in blocks for p in ps)
    tag = n.replace('.', '-')
    with open(f'{ROOT}/episodes/darija/EP{tag.zfill(2) if tag.isdigit() else tag}.txt', 'w') as f:
        for h, ps in blocks:
            if h: f.write(f'## {h}\n')
            for p in ps: f.write(p + '\n')
            f.write('\n')
    segs = oralize(blocks)
    json.dump({'episode': n, 'titre': ar, 'titre_fr': fr, 'titre_en': en, 'source': src,
               'voix': {'service': 'elevenlabs', 'voice': 'Ashraf', 'voice_id': 'D4vLXmP9Muh8Vm3xM7ih', 'model': 'eleven_v3', 'stability': 0.0},
               'segments': segs}, open(f'{ROOT}/episodes/oral/EP{tag.zfill(2) if tag.isdigit() else tag}.json', 'w'), ensure_ascii=False, indent=1)
    index.append([n, ar, fr, fmt_min(text_len)])
    # --- script (texte de référence)
    scripts += [{'pagebreak': True}, {'h1': f'Épisode {n} — {ar}'}, {'p': f'{fr} · {en}', 'color': '666666', 'size': 19},
                {'p': f"Source : {'texte darija écrit à partir de la version arabe/française (pas de darija dans le Word)' if src in ('manual_EP02', 'ep03.json') else src + '.docx, section darija'} · {text_len} caractères · durée lue {fmt_min(text_len)}", 'color': '888888', 'size': 17}]
    for h, ps in blocks:
        if h: scripts.append({'h3': h})
        for p in ps: scripts.append({'p': p, 'size': 22, 'line': 300})
    # --- script parlé
    o = [{'pagebreak': True}, {'h1': f'Épisode {n} — {ar}'}, {'p': f'{fr} · {en}', 'color': '666666', 'size': 19}]
    for s in segs:
        if s['plan'] == 'avatar': o.append({'label': f"AVATAR · caméra {s['angle']}"})
        elif s.get('broll'): o.append({'label': f"FACELESS · image b-roll ({s['titre']})" if s['titre'] else 'FACELESS · image b-roll'})
        else: o.append({'label': f"FACELESS · carte titre « {s['titre']} »"})
        o.append({'box': [s['texte']], 'size': 22})
    orals.append((n, o))
    # --- descriptions YouTube
    sec = lang_sections(src) if src not in ('manual_EP02', 'ep03.json') else lang_sections({'manual_EP02': 'Etincelle_EP2_5langues_ADAPTE', 'ep03.json': 'Etincelle_EP3_5langues_ADAPTE'}[src])
    MH = {'2': ("Tu sais ce que tu dois faire, tu veux le faire… et tu ne le fais pas ? Le problème n'est pas ton caractère : dans cet épisode, on casse le mensonge de la volonté et on découvre les six sources d'influence qui façonnent ton comportement.",
                "You know what to do, you want to do it… and you still don't? It's not a character flaw: in this episode we break the lie of willpower and discover the six sources of influence that shape your behavior."),
          '3': ("Qu'est-ce qu'une vie vraiment réussie ? Les cinq fondements, les trois habitudes des gens qui réussissent, et 40 conseils simples pour vivre ta vie de la bonne façon.",
                "What makes a life truly successful? Five foundations, the three habits of successful people, and 40 simple tips to live your life the right way.")}
    dar_hook = hook([p for _, ps in blocks for p in ps])
    fr_hook, en_hook = MH[n] if n in MH else (hook(sec.get('fr', [])), hook(sec.get('en', [])))
    d = [{'pagebreak': True}, {'h1': f'Épisode {n}'}]
    d += [{'h3': 'لمحة بالدارجة (Talim)'}, {'label': 'Titre'}, {'box': [f'{ar} | لمحة بالدارجة — الحلقة {n}']}, {'label': 'Description'},
          {'box': [x for x in [dar_hook, '', 'الكتب ديال OULBIG:', GUM, 'ألبوم Talim على Spotify (بالدارجة):', SP['dar'], '',
                   "إلا عجباتك الحلقة، دير j'aime، تابع القناة، وكتب لينا رأيك فالكومنتير.", '', HT['dar']] if x is not None]}]
    d += [{'h3': "L'Étincelle (FR)"}, {'label': 'Titre'}, {'box': [f"{fr} | L'Étincelle — Épisode {n}"]}, {'label': 'Description'},
          {'box': [fr_hook, '', "Les livres d'OULBIG :", GUM, "L'album de Talim sur Spotify (playlist en français) :", SP['fr'], '',
                   "Si l'épisode t'a plu, laisse un j'aime, abonne-toi et dis-nous en commentaire ce que tu vas appliquer.", '', HT['fr']]}]
    d += [{'h3': 'The Spark (EN)'}, {'label': 'Title'}, {'box': [f'{en} | The Spark — Episode {n}']}, {'label': 'Description'},
          {'box': [en_hook, '', "OULBIG's books:", GUM, "Talim's album on Spotify (English playlist):", SP['en'], '',
                   'If you enjoyed this episode, hit like, subscribe, and tell us in the comments what you will apply.', '', HT['en']]}]
    if yt: d += [{'label': 'Titres YouTube proposés dans le fichier Word (darija)'}, {'bullets': yt}]
    descs += d
    print(n, ar[:40], text_len, len(segs), 'hooks:', bool(dar_hook), bool(fr_hook), bool(en_hook))

head = [{'h1': 'Sommaire'}, {'table': {'cols': [700, 3600, 4300, 1300], 'head': ['Ép.', 'Titre darija', 'Titre français (L\'Étincelle)', 'Durée lue'], 'rows': index}}]
json.dump({'title': 'لمحة بالدارجة — Scripts darija, épisodes 1 à 36', 'subtitle': "Texte de référence aligné sur les fichiers Word « Etincelle_EPxx_5langues » (section darija). Numérotation identique à L'Étincelle et The Spark.", 'footer': 'OULBIG · Scripts darija', 'blocks': head + scripts}, open(f'{OUTSPEC}/scripts-darija.json', 'w'), ensure_ascii=False)
sel = [b for n, o in orals if n in ('28', '29', '30', '31', '32', '33', '33.1', '33.2', '33.3', '34', '35', '36') for b in o]
legend = [{'h1': 'Mode d\'emploi'}, {'bullets': ["AVATAR · caméra A/B/C : Talim parle face caméra, avec l'angle indiqué (rendu HeyGen).", 'FACELESS · carte titre : carte Canva plein écran avec le titre du chapitre, voix off.', 'FACELESS · image b-roll : image du chapitre avec zoom lent, la voix continue (mode mixte, environ 70 % du temps).', 'Les balises [warm], [pause], [softly], [whispers] sont lues par Eleven v3 (voix Ashraf, stabilité Creative) et ne sont pas prononcées.', 'Le texte garde la vocalisation (tachkil) du fichier Word quand elle existe, pour une meilleure prononciation.', 'Fin de chaque épisode : appel à « دير j\'aime » et à l\'abonnement.']}]
json.dump({'title': 'لمحة بالدارجة — Scripts parlés, épisodes 28 à 36', 'subtitle': 'Version à envoyer à ElevenLabs (Eleven v3), découpée en plans avatar et faceless. Les épisodes 33.1, 33.2 et 33.3 sont les trois parties courtes de l\'épisode 33.', 'footer': 'OULBIG · Scripts parlés 28–36', 'blocks': legend + sel}, open(f'{OUTSPEC}/scripts-parles-28-36.json', 'w'), ensure_ascii=False)
allo = [b for n, o in orals for b in o]
json.dump({'title': 'لمحة بالدارجة — Scripts parlés, épisodes 1 à 36', 'subtitle': 'Version complète pour la production audio et le montage.', 'footer': 'OULBIG · Scripts parlés', 'blocks': legend + allo}, open(f'{OUTSPEC}/scripts-parles-1-36.json', 'w'), ensure_ascii=False)
json.dump({'title': 'Descriptions YouTube — épisodes 1 à 36', 'subtitle': "Pour chaque épisode : لمحة بالدارجة, L'Étincelle et The Spark. Les chapitres avec minutages s'ajoutent après le montage de chaque vidéo.", 'footer': 'OULBIG · Descriptions YouTube',
           'blocks': [{'h1': 'Liens utilisés'}, {'bullets': [f"Livres d'OULBIG : {GUM}", f"Album Talim, playlist darija : {SP['dar']}", f"Album Talim, playlist française : {SP['fr']}", f"Album Talim, playlist anglaise : {SP['en']}"]}] + descs}, open(f'{OUTSPEC}/descriptions-youtube-1-36.json', 'w'), ensure_ascii=False)
