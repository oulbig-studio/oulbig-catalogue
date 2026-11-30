const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, ShadingType, BorderStyle, AlignmentType, PageBreak, Table, TableRow, TableCell, WidthType } = require('docx');

const GUM = 'https://oulbig.gumroad.com/';
const SP = {
  dar: 'https://open.spotify.com/playlist/0jFFKIkwXRTIQhL2chEIfa?si=HGwQaBc6R9GeS4ZisPiw9A',
  fr: 'https://open.spotify.com/playlist/5x4VjPlgQC6ZQ4I9mCIUgp?si=9S9upHXzR6a752I2t-X42g',
  en: 'https://open.spotify.com/playlist/4thC6DbYpB9sKkuwzrcBlT?si=fIxuCW5pRG2PdpyNt1Ns1A',
};
const AR = /[؀-ۿ]/;
const FONT = { ascii: 'Arial', hAnsi: 'Arial', cs: 'Arial' };

const HT = {
  dar: '#لمحة_بالدارجة #الدارجة_المغربية #تطوير_الذات #بودكاست #تحفيز #OULBIG #Talim',
  fr: "#LEtincelle #DeveloppementPersonnel #Motivation #PodcastFrancais #Leadership #OULBIG",
  en: '#TheSpark #PersonalDevelopment #Motivation #SelfImprovement #Leadership #Podcast #OULBIG',
};

const videos = [
 { lang: 'dar', head: 'لمحة بالدارجة — Épisode 1 (version Talim, et même texte pour la version OULBIG)',
   file: 'lamha-darija-ep01-v2.mp4 / lamha-darija-ep01-oulbig-A.mp4',
   title: '10 طرق باش تولّي شخص كيجبد الاهتمام | لمحة بالدارجة — الحلقة 1',
   desc: [
    'واش عمرك تلاقيتي شي واحد، غير كيهضر كتلقى راسك ساكت وكتسمع ليه؟ هاد الجاذبية ماشي موهبة… راها عادات، وأي واحد يقدر يتعلمها.',
    'ف هاد الحلقة من «لمحة بالدارجة»، كنشوفو عشرة ديال الطرق باش تولّي شخص كيجبد الاهتمام: من السماع المزيان، للقصص، للضحكة والتواضع.',
    '',
    'الفصول:',
    '0:00 المقدمة', '0:30 1 — سمع مزيان', '0:45 2 — بقا كتعلم', '0:58 3 — جرّب حوايج جداد', '1:10 4 — كون عندك رأي',
    '1:22 5 — حكي القصص', '1:35 6 — عندك شغف', '1:47 7 — كون راسك', '1:58 8 — الضحكة والتواضع', '2:09 9 — اهتم بالناس',
    '2:25 10 — عيش حياتك', '2:40 الخلاصة',
    '',
    'الكتب ديال OULBIG:', GUM,
    'ألبوم Talim على Spotify (بالدارجة):', SP.dar,
    '',
    'إلا عجباتك الحلقة، دير j\'aime، تابع القناة، وكتب لينا فالكومنتير شنو هي الطريقة اللي غادي تبدا بيها.',
    '', HT.dar ],
   tags: 'لمحة بالدارجة, الدارجة المغربية, تطوير الذات, الجاذبية, الشخصية, بودكاست بالدارجة, تحفيز, OULBIG, Talim' },
 { lang: 'dar', head: 'لمحة بالدارجة — Épisode 2',
   file: 'lamha-darija-ep02.mp4',
   title: 'بدّل حياتك بطاقة القدرة والإرادة | لمحة بالدارجة — الحلقة 2',
   desc: [
    'شحال من مرة قلتي «من غدا غادي نبدّل»… وجا غدا ومشى، وبقا كلشي كيف كان؟ ماشي حيت ما قادرش، ولكن حيت خاص جوج ديال الطاقات يمشيو مع بعضهم: الإرادة («بغيت») والقدرة («نقدر»).',
    'ف هاد الحلقة، سبعة ديال الخطوات باش تجمعهم وتبدا التغيير اليوم، ماشي غدا.',
    '',
    'الفصول:',
    '0:00 المقدمة', '0:25 1 — عرف آش بغيتي بالضبط', '0:41 2 — عرف علاش بغيتيه', '0:56 3 — بدا صغير',
    '1:08 4 — الاستمرارية قبل القوة', '1:23 5 — الطيحة جزء من الطريق', '1:39 6 — ختار اللي دايرين بيك',
    '1:53 7 — رتاح باش تكمّل', '2:08 الخلاصة',
    '',
    'الكتب ديال OULBIG:', GUM,
    'ألبوم Talim على Spotify (بالدارجة):', SP.dar,
    '',
    'إلا عجباتك الحلقة، دير j\'aime، تابع القناة، وكتب لينا فالكومنتير شنو هي الحاجة اللي غادي تبدا بيها.',
    '', HT.dar ],
   tags: 'لمحة بالدارجة, الإرادة, القدرة, تبديل الحياة, العادات, الدارجة المغربية, تطوير الذات, تحفيز, OULBIG, Talim' },
 { lang: 'fr', head: "L'Étincelle — Épisode 1",
   file: 'etincelle-ep1-oulbig-v2.mp4',
   title: "10 clés pour devenir quelqu'un d'inspirant | L'Étincelle — Épisode 1",
   desc: [
    "Pourquoi certaines personnes captent l'attention dès qu'elles prennent la parole ? Ce n'est ni l'argent ni le statut : ce sont des habitudes, et elles s'apprennent.",
    "Dans ce premier épisode de L'Étincelle, l'émission dédiée au leadership, à l'entrepreneuriat et à votre définition personnelle du succès, OULBIG partage 10 clés pour devenir une personne inspirante.",
    '',
    'Chapitres :',
    '0:00 Introduction', '0:36 Clé 1 — Développer de nouvelles compétences et rencontres', '0:57 Clé 2 — Rester curieux et ouvert',
    '1:07 Clé 3 — Apprendre à raconter des histoires', '1:18 Clé 4 — Écouter avec compassion', '1:32 Clé 5 — Poser les bonnes questions',
    '1:42 Clé 6 — Partager ses valeurs', '1:55 Clé 7 — Lire beaucoup', "2:06 Clé 8 — Cultiver le sens de l'humour",
    '2:18 Clé 9 — S\'entourer de gens inspirants', '2:29 Clé 10 — Être non conventionnel',
    '',
    "Les livres d'OULBIG :", GUM,
    "L'album de Talim sur Spotify (playlist en français) :", SP.fr,
    '',
    "Si l'épisode t'a plu, laisse un j'aime, abonne-toi, et dis-nous en commentaire quelle clé tu vas appliquer dès cette semaine.",
    '', HT.fr ],
   tags: "L'Étincelle, développement personnel, leadership, charisme, personne inspirante, motivation, podcast français, OULBIG" },
 { lang: 'fr', head: "L'Étincelle — Épisode 2",
   file: 'etincelle-ep2.mp4',
   title: "Pourquoi tu ne changes pas (même quand tu le veux) | L'Étincelle — Épisode 2",
   desc: [
    "Tu sais ce que tu dois faire, tu veux le faire… et tu ne le fais pas ? Le problème n'est pas ton caractère. Dans cet épisode, on casse le plus gros mensonge sur le changement : le mensonge de la volonté.",
    "OULBIG présente les six sources d'influence qui façonnent ton comportement, puis une méthode en quatre étapes pour devenir le scientifique de toi-même et changer pour de bon.",
    '',
    'Chapitres :',
    '0:00 Introduction', '1:15 Le mensonge de la volonté', "2:20 Les six sources d'influence",
    '3:08 Levier 1 — Ta motivation personnelle', '3:19 Levier 2 — Ton pouvoir personnel', '3:29 Levier 3 — La motivation sociale',
    '3:43 Levier 4 — Le pouvoir social', '3:53 Levier 5 — La récompense', '4:03 Levier 6 — Ton environnement',
    '4:34 Deviens le scientifique de toi-même', '5:56 Étape 1 — Tes moments critiques', '6:11 Étape 2 — Tes comportements vitaux',
    '6:28 Étape 3 — Les 6 sources en même temps', "6:50 Étape 4 — D'un mauvais jour, une leçon", "7:08 Le test d'endurance",
    '8:17 Tombe en avant',
    '',
    "Les livres d'OULBIG :", GUM,
    "L'album de Talim sur Spotify (playlist en français) :", SP.fr,
    '',
    "Si l'épisode t'a plu, laisse un j'aime, abonne-toi, et dis-nous en commentaire quel levier tu vas activer en premier.",
    '', HT.fr ],
   tags: "L'Étincelle, volonté, changer de vie, habitudes, six sources d'influence, développement personnel, motivation, podcast français, OULBIG" },
 { lang: 'en', head: 'The Spark — Episode 1',
   file: 'spark-ep1-oulbig.mp4',
   title: '10 Keys to Becoming Someone Inspiring | The Spark — Episode 1',
   desc: [
    "Why do some people hold a room the moment they start talking? It isn't money or status: it's habits, and anyone can learn them.",
    'In the first episode of The Spark, a show about leadership, entrepreneurship and your own definition of success, OULBIG shares 10 keys to becoming someone inspiring.',
    '',
    'Chapters:',
    '0:00 Introduction', '0:29 Key 1 — Build new skills and new connections', '0:48 Key 2 — Stay curious, stay open',
    '0:58 Key 3 — Learn to tell stories', '1:08 Key 4 — Listen with compassion', '1:21 Key 5 — Ask the right questions',
    '1:31 Key 6 — Share your values', '1:45 Key 7 — Read a lot', '1:57 Key 8 — Cultivate your sense of humor',
    '2:09 Key 9 — Surround yourself with inspiring people', '2:21 Key 10 — Be unconventional',
    '',
    "OULBIG's books:", GUM,
    "Talim's album on Spotify (English playlist):", SP.en,
    '',
    'If you enjoyed this episode, hit like, subscribe, and tell us in the comments which key you will start with this week.',
    '', HT.en ],
   tags: 'The Spark, personal development, leadership, charisma, inspiring people, motivation, self improvement, podcast, OULBIG' },
 { lang: 'en', head: 'The Spark — Episode 2',
   file: 'spark-ep2.mp4',
   title: "Why You Don't Change (Even When You Want To) | The Spark — Episode 2",
   desc: [
    "You know what to do, you want to do it… and you still don't? It's not a character flaw. In this episode we break the biggest lie ever told about change: the lie of willpower.",
    'OULBIG walks through the six sources of influence that shape your behavior, then a four-step method to become your own scientist and make change last.',
    '',
    'Chapters:',
    '0:00 Introduction', '1:26 The lie of willpower', '2:39 The six sources of influence',
    '3:30 Lever 1 — Personal motivation', '3:40 Lever 2 — Personal ability', '3:50 Lever 3 — Social motivation',
    '4:04 Lever 4 — Social ability', '4:16 Lever 5 — The reward', '4:27 Lever 6 — Your environment',
    '4:58 Become your own scientist', '6:20 Step 1 — Your critical moments', '6:37 Step 2 — Your vital behaviors',
    '6:52 Step 3 — All six sources at once', '7:18 Step 4 — Turn a bad day into a lesson', '7:38 The endurance test',
    '8:51 Fall forward',
    '',
    "OULBIG's books:", GUM,
    "Talim's album on Spotify (English playlist):", SP.en,
    '',
    'If you enjoyed this episode, hit like, subscribe, and tell us in the comments which lever you will pull first.',
    '', HT.en ],
   tags: 'The Spark, willpower, change your life, habits, six sources of influence, personal development, motivation, podcast, OULBIG' },
];

const BOX = { type: ShadingType.CLEAR, fill: 'F5F1EA', color: 'auto' };
function line(t, opts = {}) {
  const m = (t || '').match(/[A-Za-z\u00C0-\u024F\u0600-\u06FF]/);
  const rtl = !!m && AR.test(m[0]);
  return new Paragraph({
    bidirectional: rtl, alignment: rtl ? AlignmentType.START : AlignmentType.LEFT,
    shading: opts.box ? BOX : undefined,
    border: opts.box ? { left: { style: BorderStyle.SINGLE, size: 12, color: 'C8102E', space: 8 } } : undefined,
    spacing: { after: opts.after ?? 40 }, indent: opts.box ? { left: 200, right: 200 } : undefined,
    children: [new TextRun({ text: t || ' ', rightToLeft: rtl, font: FONT, size: opts.size || 21, bold: opts.bold, color: opts.color })],
  });
}
const label = t => new Paragraph({ spacing: { before: 200, after: 80 }, keepNext: true,
  children: [new TextRun({ text: t, bold: true, font: FONT, size: 20, color: '7A7A7A', allCaps: true })] });

const children = [
  new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun('Descriptions YouTube — chaîne @oulbig')] }),
  line('Titres, descriptions (avec chapitres), hashtags et tags pour les 6 vidéos produites, puis les descriptions des 3 playlists en fin de document. Chaque bloc grisé se copie tel quel dans YouTube Studio.', { after: 120 }),
  new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun('Liens utilisés')] }),
  line("Livres d'OULBIG (Gumroad) : " + GUM),
  line('Album Talim, playlist darija : ' + SP.dar),
  line('Album Talim, playlist française : ' + SP.fr),
  line('Album Talim, playlist anglaise : ' + SP.en, { after: 120 }),
  new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun('À savoir avant de coller')] }),
  line("Chapitres : YouTube les active si la liste commence à 0:00, compte au moins 3 entrées et que chaque chapitre dure au moins 10 secondes. Les minutages ci-dessous respectent ces règles."),
  line("Hashtags : les 3 premiers s'affichent au-dessus du titre. Les apostrophes et accents sont retirés des hashtags (#LEtincelle) pour qu'ils restent cliquables."),
  line('Tags : à coller dans le champ « Tags » de YouTube Studio (séparés par des virgules).'),
];
videos.forEach((v, i) => {
  children.push(new Paragraph({ children: [new PageBreak()] }));
  children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(v.head)] }));
  children.push(line('Fichier : ' + v.file, { color: '7A7A7A', size: 18 }));
  children.push(label('Titre'));
  children.push(line(v.title, { box: true, bold: true }));
  children.push(label('Description'));
  v.desc.forEach(t => children.push(line(t, { box: true, after: 0 })));
  children.push(label('Hashtags'));
  children.push(line(HT[v.lang], { box: true }));
  children.push(label('Tags'));
  children.push(line(v.tags, { box: true }));
});

const playlists = [
 { lang: 'dar', head: 'Playlist « لمحة بالدارجة »', title: 'لمحة بالدارجة', desc: [
   '«لمحة بالدارجة» — بودكاست بالدارجة المغربية على تطوير الذات والحياة اليومية.',
   'فكل حلقة، كنعطيوك لمحة قصيرة فيها أفكار بسيطة وعملية: كيفاش تولّي شخص كيجبد الاهتمام، كيفاش تبدّل عاداتك، تقرا، تتعلم، وتعيش حياتك بمعنى.',
   'بلا تعقيد، بلغتنا، وبطريقة كتوصل للقلب.',
   '',
   'الكتب ديال OULBIG:', GUM,
   'ألبوم Talim على Spotify (بالدارجة):', SP.dar,
   '',
   'دير j\'aime، تابع القناة وفعّل الجرس باش ما تفوتكش حتى حلقة. وكتب لينا فالكومنتير المواضيع اللي بغيتي نهضرو عليها.',
   'بالفرنسية: «L\'Étincelle» · بالإنجليزية: «The Spark» — نفس الروح، بلغات أخرى.',
   '', HT.dar ] },
 { lang: 'fr', head: "Playlist « L'Étincelle »", title: "L'Étincelle — Le podcast du développement personnel", desc: [
   "L'Étincelle, c'est le podcast d'OULBIG, écrivain et spécialiste du développement personnel, dédié au leadership, à l'entrepreneuriat et à votre définition personnelle du succès.",
   "Chaque épisode allume une étincelle : des idées concrètes pour devenir une personne inspirante, comprendre pourquoi on ne change pas (même quand on le veut) et transformer ses habitudes pour de bon.",
   "Pas de formules magiques : des clés simples, des exemples, et une méthode à appliquer dès aujourd'hui.",
   '',
   "Les livres d'OULBIG :", GUM,
   "L'album de Talim sur Spotify (playlist en français) :", SP.fr,
   '',
   "Abonne-toi et active la cloche pour ne manquer aucun épisode. Dis-nous en commentaire les sujets que tu veux qu'on aborde.",
   "Aussi en anglais : « The Spark » · en darija : « لمحة بالدارجة ».",
   '', HT.fr ] },
 { lang: 'en', head: 'Playlist « The Spark »', title: 'The Spark — A Personal Development Podcast', desc: [
   "The Spark is OULBIG's podcast. OULBIG is a writer and personal development specialist, and the show is about leadership, entrepreneurship and your own definition of success.",
   "Every episode lights a spark: practical ideas to become someone inspiring, understand why we don't change (even when we want to), and build habits that last.",
   'No magic formulas: simple keys, real examples, and a method you can apply today.',
   '',
   "OULBIG's books:", GUM,
   "Talim's album on Spotify (English playlist):", SP.en,
   '',
   "Subscribe and turn on notifications so you never miss an episode. Tell us in the comments what you'd like us to talk about next.",
   'Also in French: "L\'Étincelle" · in Moroccan Darija: "لمحة بالدارجة".',
   '', HT.en ] },
];
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun('Descriptions des playlists')] }));
children.push(line("À coller dans YouTube Studio : Contenu, puis Playlists, puis le crayon sur la playlist. Visibilité publique, ordre des vidéos de la plus ancienne à la plus récente.", { after: 120 }));
playlists.forEach((v, i) => {
  if (i) children.push(new Paragraph({ children: [new PageBreak()] }));
  children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(v.head)] }));
  children.push(label('Titre de la playlist'));
  children.push(line(v.title, { box: true, bold: true }));
  children.push(label('Description'));
  v.desc.forEach(t => children.push(line(t, { box: true, after: 0 })));
});

const doc = new Document({
  styles: {
    default: { document: { run: { font: 'Arial', size: 21 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: 'Arial', size: 40, bold: true, color: '1F1F1F' }, paragraph: { spacing: { before: 0, after: 160 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', run: { font: 'Arial', size: 30, bold: true, color: 'C8102E' }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', run: { font: 'Arial', size: 24, bold: true }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  sections: [{ properties: { page: { margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } }, children }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(process.argv[2], b));
