# -*- coding: utf-8 -*-
# Données de production : personnages (tags) et plans de chaque épisode.
# Chaque plan : (numéro, durée gardée en s, [références], scène en anglais, voix off / dialogue en français)
C = {
 'H': "the young man from the H reference (light-brown skin, very short black curly buzz cut, light stubble, cream ribbed crew-neck sweater, camel wool overcoat)",
 'H19': "the young man from the H reference at 19 (same face, very short black curly buzz cut, clean-shaven, dark navy parka, jeans, backpack)",
 'H16': "the teenage boy from the H-16 reference (same face as H, 16, very short black hair, clean-shaven, slim, navy zip hoodie over a light grey t-shirt, blue jeans, white sneakers, black backpack)",
 'H13': "the boy from the H-16 reference at 13 (same face, younger and smaller, clean-shaven, t-shirt and jeans)",
 'BEA17': "the teenage girl from the Béa-17 reference (long dark curly hair loose, light freckles, amber-brown eyes, navy cardigan over a white shirt, dark jeans, colour-coded notebooks blue, red and green)",
 'BEA': "the young woman from the Béa reference (dark curly hair in a low bun with loose curls framing her face, light freckles, amber-brown eyes, long cream wool coat over a charcoal turtleneck)",
 'KALL': "KALL from his reference (black wavy hair, short beard and goatee, easy warm smile, open rust-terracotta overshirt over a white t-shirt, beige chinos, white sneakers)",
 'KALL17': "the teenage KALL from his 17-year-old reference (curly black hair, clean-shaven, easy smile, open terracotta shirt over a white t-shirt, light blue jeans)",
 'ZED': "Zed from his reference (short black curly hair, light stubble, calm observant eyes, dry half smile, plain charcoal crew-neck sweater, dark jeans)",
 'ZED17': "the teenage Zed from his 17-year-old reference (short black curly hair, clean-shaven, charcoal sweatshirt, wired earphones around his neck)",
 'ANIS': "Anis from his reference (slicked-back black hair, full trimmed beard, intense direct gaze, navy bomber jacket over a grey t-shirt)",
 'ANIS17': "the teenage Anis from his 17-year-old reference (short black hair combed back, clean-shaven, serious gaze, navy bomber jacket over a grey t-shirt, physics textbook)",
 'SAFAA': "Safaa from her reference at 17 (sleek dark hair in a low side-parted bun, wide radiant smile, olive green jacket)",
 'MERE': "the mother from her home reference (red headwrap, curly black hair, gold hoop earrings, olive-green kaftan, cream apron)",
 'PERE': "the father from his home reference (short black hair with grey temples, greying beard, beige cotton house tunic, babouches)",
 'SOEUR': "the sister from her reference (black hijab, white hoodie, wide black trousers)",
 'FRERE': "the brother from his 16-year-old reference (big curly black hair, faded denim jacket, white t-shirt)",
 'CALLIG': "the old calligrapher from his reference (red fez, round wire glasses, long white beard, brown djellaba, cream wool vest)",
 'MINOU': "Minou the cat from his reference (grey and white tabby with dark stripes, white chest and paws, curved tail, golden-yellow eyes)",
 'BEAMERE': "Béa's mother from her reference (tall elegant woman about 50, sleek golden blonde shoulder-length hair, navy tailored coat, structured handbag)",
 'N': "N. from her reference (straight dark brown chin-length bob, thin round metal glasses, no makeup, dark green hooded raincoat, burgundy sweater)",
}
REF = {'H':'H-reference.webp','H19':'H-reference.webp','H16':'H-16ans-reference.jpg','H13':'H-16ans-reference.jpg','BEA17':'Bea-17ans-reference.jpg','BEA':'Bea-reference.webp',
 'KALL':'KALL-reference.jpg','KALL17':'KALL-17ans-reference.jpg','ZED':'Zed-reference.jpg','ZED17':'Zed-17ans-reference.jpg','ANIS':'Anis-reference.jpg','ANIS17':'Anis-17ans-reference.jpg',
 'SAFAA':'Safaa-reference.jpg','MERE':'Mere-maison-reference.jpg','PERE':'Pere-maison-reference.jpg','SOEUR':'Soeur-reference.png','FRERE':'Frere-16ans-reference.jpg','CALLIG':'Calligraphe-reference.png',
 'MINOU':'Minou-reference.jpg','BEAMERE':'Mere-de-Bea-reference.jpg','N':'N-reference.jpg'}

EP = {}
EP[1] = ("Le Retour", [
 (1,3,['H','BEA'],"Modern supermarket aisle under cold white neon light. {H} freezes, holding a shopping basket, staring. At the far end of the aisle {BEA} slowly turns her head and their eyes meet. Shallow depth of field, subtle slow motion","(pas de voix, battement de cœur)"),
 (2,2,[],"CARTON (pas de vidéo) : « 4 jours plus tôt »",""),
 (3,7,[],"Golden hour. A coach bus drives along a straight road across a vast ochre plain toward Marrakech, the jagged Atlas mountains on the horizon, the red city walls glowing, dust floating in the light. Slow aerial tracking shot","Le soleil disparaissait lentement derrière les remparts rouges. Et moi, je rentrais enfin."),
 (4,4,['H'],"Inside an old Moroccan intercity coach at sunset, warm orange light through the windows. {H} sits up at the window seat, moved. Next to him an old Moroccan man in a grey djellaba wakes up slowly and leans over his shoulder to look out the window","(le vieil homme) Marrakech."),
 (5,5,['H'],"Dusk at a busy Marrakech bus station, mopeds, vendors, dust in warm light. {H} steps off a coach pulling a rolling suitcase by the handle, stops, closes his eyes and breathes in deeply with a soft relieved smile. Slow push-in toward his face. He carries nothing else in his hands","Là-bas, l'air n'avait pas d'odeur."),
 (6,4.5,['H'],"A row of beige Marrakech petit taxis at dusk; a driver leaning on his car door waves. {H} smiles, shakes his head politely and walks away on foot toward the red city walls, pulling his rolling suitcase. Tracking shot from behind","Ce soir-là, je ne voulais pas de vitre entre la ville et moi."),
 (7,5,['H'],"Narrow Marrakech medina alley at blue hour, wrought-iron lanterns casting golden light on ochre walls. {H} walks slowly toward camera pulling a rolling suitcase by the handle, looking around with emotion. An old man with prayer beads passes by. Handheld camera","(appel à la prière)"),
 (8,4,['H'],"A narrow medina alley in warm lantern light. A grey donkey loaded with woven palm mats crosses the alley slowly and majestically. In the soft-focus background {H} walks behind, pulling his rolling suitcase by the handle, and stops to let the donkey pass, smiling. The suitcase never moves on its own. Low camera angle","—"),
 (9,4,['H'],"A traditional wood-fired bakery in the medina at dusk: glowing embers in a domed oven, a baker sliding round Moroccan breads out with a long wooden peel. {H} watches from the street, seen from behind in the foreground, out of focus","Le vendredi, mon père m'y envoyait acheter le pain."),
 (10,4.8,['H'],"A low worn ochre stone wall in a medina alley at blue hour. {H} stops and touches the top of the wall, which only reaches his mid-thigh, with a nostalgic smile. A soft translucent memory appears for a moment: two 14-year-old boys sitting on the same wall, laughing, then it fades away","C'est sur ce mur que j'avais appris à mentir sur mes sentiments."),
 (11,7,['H'],"A small medina square at dusk, a dry old stone fountain full of dead leaves and dust. {H} stands still in front of it, one hand on his rolling suitcase, melancholic, remembering. Very slow push-in toward his face","C'est là, un certain hiver, que j'avais attendu une heure et demie quelqu'un qui n'était jamais venu."),
 (12,5,['CALLIG'],"Night, a tiny calligraphy shop in the medina. {CALLIG} sits cross-legged on a worn burgundy velvet cushion, writing flowing Arabic calligraphy with a reed pen on thick cream paper; a small brass oil lamp makes shadows dance. Close-up on the hand and the Arabic letters, then his serene face","—"),
 (13,5,['CALLIG','H'],"Same tiny calligraphy shop at night. {CALLIG} slowly raises his eyes from his Arabic calligraphy and looks at {H} standing in the doorway with his rolling suitcase, with a calm, knowing, kind smile. Over-the-shoulder shot from behind the young man, oil lamp glow","(calligraphe) Tu es de retour, jeune homme. — (H) Oui. Je suis de retour."),
 (14,8,['CALLIG'],"Close-up of {CALLIG} dipping his reed pen in ink without looking up, lips moving slowly as he speaks, then a short final nod and back to his Arabic calligraphy. The oil lamp flame trembles. Very slow push-in, warm amber light","(calligraphe) On revient toujours pour quelqu'un. Même quand ce quelqu'un n'est plus là. Surtout quand ce quelqu'un n'est plus là."),
 (15,4,['H','BEA17'],"Extreme close-up of the eyes of {H} in warm lantern light, a tear of light forming; the image softly flashes into a memory: a high-school classroom door opening in pale slanting November light, chalk dust floating; {BEA17} hesitates two seconds on the threshold, her hand on the door frame","Béa."),
 (16,6,['H'],"Night, a quiet sloping residential street in Marrakech, a flickering street lamp, white jasmine spilling over a wall. {H} walks up pulling his rolling suitcase by the handle, stops in front of a carved wooden family door, sets the suitcase down, hesitates one second, then knocks twice. Static camera, then slow push-in on his hand","J'étais revenu pour elle. Pour, peut-être, dire enfin ce que je n'avais jamais dit. (À suivre…)"),
])
EP[2] = ("La Chambre Bleue", [
 (1,5,['H'],"Dark bedroom at dawn. {H}, in a plain t-shirt, wakes up abruptly in a narrow single bed and sits up breathing hard, soft grey morning light, a painting of green trees on the wall in front of the bed","Très tôt le lendemain matin, je me réveillai en sursaut. Le rêve de la chambre bleue était revenu."),
 (2,5,['BEA17'],"Dream sequence: a bedroom with deep midnight-blue walls, {BEA17} sits on the floor with her back against the wall, knees folded, laughing softly, pale November afternoon light, dreamy soft glow, slow push-in","Dans ce rêve, Béa était assise dans ma chambre. Ses murs étaient d'un bleu profond."),
 (3,4,['BEA17'],"Dream: close-up of {BEA17} tilting her head as she smiles, blue light, hair moving slightly, the image slowly blurs and dissolves into white","Le rêve heureux est le seul endroit où l'on peut perdre deux fois la même personne."),
 (4,5,['H'],"{H}, in a plain t-shirt, lies back in bed staring at the ceiling, eyes wet, morning light, the green painting on the wall, static camera","—"),
 (5,5,['H'],"A Moroccan family living room: new navy-blue armchairs, warm golden-beige walls. {H} sits in one armchair and runs his hand over the fabric, gentle morning light from the garden window","—"),
 (6,5,['H'],"A hallway with framed paintings: Marrakech rooftops seen from above, a lake with reeds, and a woman seen from behind at the entrance of an alley at sunset. {H} stops in front of that last painting, troubled. Slow push-in on the painting","—"),
 (7,4,['H'],"A small lush Moroccan garden: mint, rosemary, jasmine, geraniums overflowing from pots, a green watering can against the wall, a peach tree with huge pink-orange peaches like lanterns. {H} picks a peach and bites into it, juice running on his fingers","Les fauteuils changent de couleur. Les pêches ont toujours le même goût."),
 (8,4,['PERE'],"In the garden, {PERE} holds his green watering can and looks up at the peach tree with a half smile, lips moving as he speaks calmly","(père) C'est la prière et la patience."),
 (9,5,['MERE','PERE','SOEUR','FRERE','H'],"Moroccan breakfast ceremony in a warm kitchen: {MERE} folds msemen on a floured counter, {PERE} pours mint tea from high to make foam, {SOEUR} sets out honey and olives, {FRERE} cuts fruit clumsily, {H} sets the table; everyone moves in quiet harmony","—"),
 (10,4,['SOEUR','H'],"At the breakfast table, {SOEUR} looks straight at {H} and speaks sincerely, lips moving, glasses of mint tea steaming between them; he answers softly, moved","(sœur) Quand tu es parti, tu as laissé un grand vide dans cette maison. — (H) Tu m'as manqué aussi."),
 (11,8,['MERE','H'],"{MERE} washes dishes at the sink, hands in warm water, eyes on the garden window, talking with a teasing smile; {H} beside her dries a plate, both laughing","(mère) Après ton départ… on a compris que c'était toi qui mangeais tout. Tu mangeais pour cinq."),
 (12,8,['H'],"Night. {H} sits alone on the edge of his bed under the green painting; the room slowly turns deep blue as if the dream is coming back; he looks toward the window. Slow push-in to his face","Ce rêve n'était pas un adieu. C'était une convocation. (À suivre…)"),
])
EP[3] = ("Minou", [
 (1,4,['MERE'],"Evening, living room with navy-blue armchairs. {MERE} holds a glass of mint tea with both hands, eyes on the glass, lips moving as she speaks gently","(mère) Tu te souviens de lui ?"),
 (2,5,['MINOU','H13'],"Flashback, cold bright November morning, golden low sun. A tiny kitten version of {MINOU} appears in the frame of a Moroccan front door and walks in confidently like the owner of the house; {H13} watches, amazed","Minou arriva chez nous un matin de novembre."),
 (3,5,['MINOU'],"The kitten {MINOU} inspects the living room and the kitchen like a buyer visiting a house, then jumps onto a boy's bed and settles there, golden eyes half closed","Il s'installa sur mon lit. Pas sur un lit au hasard : sur le mien."),
 (4,5,['MINOU','H13'],"Night: headlights from passing cars cast moving shadows on a bedroom wall; {MINOU} leaps and chases the shadows with total concentration, then sits puzzled in front of the empty wall; {H13} laughs in bed","—"),
 (5,5,['MINOU','H16'],"{H16} studies late at a desk under a lamp; the grown {MINOU} sits at the edge of the circle of light watching him, purring","—"),
 (6,4,['MINOU','MERE'],"{MINOU} scratches the front door; {MERE} opens it and the cat slips out into the medina alley; she smiles","(mère) Il sait ce qu'il fait."),
 (7,4,['MERE','PERE','SOEUR'],"Evening: a small plate of cat food untouched near the front door; the family glance at the door during dinner in worried silence","Un matin, Minou ne fut pas là. Ni le soir. Ni le suivant."),
 (8,5,['SOEUR','MINOU'],"A younger {SOEUR} (about 15) kneels and looks under the sofa, she freezes; reveal: {MINOU} hidden in the darkest narrow space under the sofa, barely breathing","Le troisième jour, c'est ma sœur qui le trouva. Il était rentré pour mourir."),
 (9,8,['H16','MINOU'],"Close-up: {H16} holds the dying {MINOU} in his two hands; the cat looks at him one last time with veiled golden eyes, then slowly closes its eyes; tears in the boy's eyes, very soft light","Je le pris dans mes mains. Il était soudain si léger. Puis il ferma les yeux."),
 (10,5,['PERE','MERE','SOEUR','H16'],"Night in the garden: {PERE} digs a small grave under a jasmine bush with an old spade, {MERE} stands with her hands in her apron pockets, {SOEUR} cries silently, {H16} presses the fresh earth with his palm","Tout l'amour du monde ne tient pas la main de la mort."),
 (11,4,['H'],"Present day, the same corner of the garden at night: the jasmine has grown huge and covers the wall with white flowers; {H} stands in front of it","La perte ne demande pas la permission."),
 (12,8,['BEA17'],"Slow dissolve from white jasmine flowers to a high-school classroom door in pale November light; the door slowly opens and {BEA17} hesitates on the threshold, face half in shadow","Comment aimer ce qui ne reste pas ? (À suivre…)"),
])
EP[4] = ("KALL, Zed et la nuit", [
 (1,4,['H'],"Afternoon, {H} in his bedroom (overcoat off), phone to his ear, smiling","(H) Alo, salut mon pote, c'est H. Ça va ?"),
 (2,4,['KALL'],"{KALL} on a Marrakech rooftop café terrace, phone to his ear, lighting up with joy, lips moving","(KALL) Ça va ! T'es où là, t'es revenu ou pas encore ?"),
 (3,8,['KALL'],"{KALL} on the phone gesturing with his free hand, excited, sunset behind him","(KALL) Respect, mon frère ! Faut fêter ça… Welcome back home, édition deluxe. Dix-sept heures, chez toi."),
 (4,8,[],"Close-up of a smartphone screen: a text conversation; a reply appears 30 seconds later; a hand puts the phone away","J'écrivis aussi à Zed. « Je suis là. Comme si j'allais rater ça. »"),
 (5,5,['KALL','H'],"5:10 pm at a family front door: {KALL} looks {H} up and down like an art expert dating a painting, then grins and speaks","(KALL) T'as pris de la maturité. Vraiment."),
 (6,4,['ZED'],"A café in Guéliz: {ZED} sits with a half-finished coffee, his phone face down on the table; he sees his friends arrive and speaks dryly, lips moving","(Zed) Il arrive, le diplômé. Je me lève ou je reste assis ?"),
 (7,5,['H','ZED'],"{H} pulls a chair and sits, pointing at {ZED} with a smile; Zed raises an eyebrow and answers deadpan","(H) Tu restes assis… — (Zed) Déjà des ordres. Ça va vite, la maturité."),
 (8,5,['H','KALL','ZED'],"Night montage: {H}, {KALL} and {ZED} cross Marrakech, a rooftop terrace on the ramparts with the Atlas turning blue then purple, a medina café owner winking, a hidden pizzeria in a Guéliz alley","—"),
 (9,5,['H','KALL','ZED'],"Late night rooftop terrace, the Atlas a dark line against a black sky, mint tea steaming; {KALL} and {ZED} laugh hard, {H} laughs too","—"),
 (10,8,['H'],"Close-up of {H}: the laughter fades, he looks down into his tea glass, a name rising in his throat; he raises the glass to his lips instead and says nothing; friends' laughter blurred in the background","Et je sentis son nom monter dans ma gorge. Béa. Mais je laissai passer le moment."),
 (11,6,['H'],"Empty medina alley at night, chairs turned over on café tables, lanterns still glowing; {H} walks home alone, slow tracking shot from behind","Il manquait quelqu'un à notre table. (À suivre…)"),
])
EP[5] = ("Le Lac Thacker", [
 (1,8,['H16','KALL17','ZED17'],"6 am, an almost empty Moroccan bus station, pale cold light, buzzing neon; {H16}, {KALL17} and {ZED17} with backpacks and thermos flasks, excited and sleepy","Un samedi de mars. Nous étions jeunes, et nous ne le savions pas."),
 (2,5,['H16'],"Through a coach window: twisted olive trees, almond trees in white and pink blossom, green fields, mud-brick villages; {H16} rests his forehead against the cold glass","—"),
 (3,8,['ZED17','H16'],"Inside the coach, {ZED17} puts his earphones back in his pocket and starts talking warmly to {H16}, lips moving","(Zed) Tout le monde attend que l'autre commence. Personne ne commence."),
 (4,5,['H16','KALL17','ZED17'],"A crowded 15-seat minibus with 25 people on a dirt road, a woman with a birdcage on her knees, an old man smiling; the three teenage friends squeezed together, laughing","—"),
 (5,5,[],"Reveal: around a red dirt track, a calm lake appears suddenly, milky blue-green water, hills with wild grass and yellow broom, reeds trembling, ducks swimming in a line, immense sky","Le lac apparut au détour d'une piste de terre rouge."),
 (6,5,['H16','KALL17'],"By the lake, {H16} unpacks his backpack piece by piece: a camping hammock, two inflatable mattresses, three fishing rods, a gas canister, a small stove; {KALL17} stares in disbelief and speaks","(KALL) Un hamac. Tu as apporté un hamac."),
 (7,5,['ZED17','H16','KALL17'],"{ZED17} lets one second of silence pass, then speaks with a flat face; the three teenage friends burst into uncontrollable laughter, bent over","(Zed) Tu prévois de rester combien de jours ?"),
 (8,5,['H16','KALL17','ZED17'],"The three teenage friends fishing at the edge of the lake at noon, sunlight sparkling on the water, nothing biting, talking and staying peacefully silent","—"),
 (9,8,['KALL17','H16','ZED17'],"Lunch on the grass: chicken cooking on a small stove, bread, olives; {KALL17} tells a story with big gestures, the two others crying with laughter","(KALL) …On les a appelés les big beignes."),
 (10,5,['H16'],"{H16} lies in a hammock between two trees, smiling, watching his friends","Le hamac était une lettre d'amour que personne ne lisait comme telle."),
 (11,8,['H16','KALL17','ZED17'],"Sunset over the lake: the water turns gold, then pink, then purple, then silver-grey; the three friends sit shoulder to shoulder in silence; slow push-in on {H16}, lost in thought","Béa aurait aimé ce lac. (À suivre…)"),
])
EP[6] = ("Je lui ai dit", [
 (1,5,['H'],"9 am, a classic Marrakech café with a big window on the street. {H} waits at a small table with a coffee","—"),
 (2,5,['ANIS','H'],"{ANIS} arrives ten minutes late, sits down, orders a black coffee without sugar and looks at {H} with frank attention, lips moving","(Anis) T'as l'air différent. Plus posé."),
 (3,6,['ANIS'],"Close-up of {ANIS} slowly putting down his cup, a contained tremble in his face, lips moving","(Anis) Je lui ai dit."),
 (4,8,['ANIS17'],"Flashback: a high-school physics lab; {ANIS17} works as lab partner next to a bright, organised girl with a ponytail (L.); they share the same experiment, she laughs at her own calculation mistake","Ils furent binômes en TP, et le restèrent jusqu'à l'école d'ingénieurs."),
 (5,6,['ANIS'],"Flashback: an engineering school corridor after a thermodynamics lab; {ANIS} speaks to a young woman (L.) with total sincerity; she stares at him in silence, shocked","Un mardi. Dans le couloir, après les TP."),
 (6,6,['ANIS','H'],"Back in the café: {ANIS} turns his empty cup between his fingers, looks out of the window, then back at {H}, and answers","(Anis) Non. J'aurais regretté de ne pas l'avoir fait."),
 (7,6,['H'],"Close-up of {H}, admiration mixed with hidden shame in his eyes","À un moment, le silence pèse plus lourd que le pire des refus."),
 (8,8,['H'],"Midday, {H} walks home slowly through sunlit medina alleys, deep in thought, the shadows short","Et si elle était encore là ? À quelques quartiers de moi ?"),
 (9,5,['H'],"{H} stops in the middle of an alley, raises his head, a decision forming in his eyes","Je ne voulais pas, moi non plus, regretter toute ma vie de m'être tu. (À suivre…)"),
])
EP[7] = ("Deux secondes sur le seuil", [
 (1,5,['H16'],"Flashback, first day of high school: {H16} alone in front of a crowded notice board, running his finger down a list of unknown names, others laughing in groups behind him","Le premier jour, je dus m'inscrire seul."),
 (2,5,['H16'],"An evening writing class at a French institute: {H16} writes about an old heavy ornate antique key; the image of a large antique key glows softly over the page","Une clef ancienne. Le symbole d'une porte que je n'avais pas encore trouvée."),
 (3,5,['H16'],"Maths class: {H16} solves a hard algebra problem at the blackboard, chalk in hand, the class silent; a girl with big eyes looks at him with recognition","—"),
 (4,8,['H16','BEA17'],"A Tuesday in November, maths class, pale slanting light and chalk dust floating; the door opens and {BEA17} hesitates two seconds on the threshold, her hand on the door frame, looking for a free seat; at the back {H16} looks up","Elle hésita sur le seuil. Deux secondes qui allaient décider de tout."),
 (5,6,['BEA17','H16'],"{BEA17} crosses the classroom and sits two rows in front of {H16}; nobody notices except him","Personne, sauf moi, ne sut que quelque chose venait d'arriver."),
 (6,6,['BEA17'],"Close-ups of {BEA17} in class: she nibbles the end of her pen on a hard problem, tilts her head when she smiles, arranges her colour-coded notebooks in the same order","Je la regardais. J'apprenais ses gestes par cœur."),
 (7,6,['BEA17'],"English class: {BEA17} speaks confidently to the class, mixing English and French, the class laughing; a fleeting sadness in her eyes","« A sympathy girl ignored by all. »"),
 (8,5,['H16'],"{H16} watches her from his desk, recognising his own loneliness, his pen frozen above the page","Elle avait au-dehors l'aisance que je n'avais qu'au-dedans."),
 (9,4,['H16'],"School corridor: {H16} stops in front of a handmade poster with masks and garlands announcing a masked ball","(À suivre…)"),
])
EP[8] = ("Le Bal Masqué", [
 (1,5,['H16'],"A school party hall decorated with garlands and coloured lights, music, teenagers in costumes; {H16} in a simple costume enters, nervous","—"),
 (2,8,['BEA17'],"{BEA17} and her friends, splendid in costumes and eye masks, dance together under coloured lights, laughing","Cette danse me la fit désirer jusqu'au vertige."),
 (3,6,['H16'],"{H16} gathers his courage and walks across the dance floor toward the group of girls","—"),
 (4,5,['H16','BEA17'],"{H16} greets one of the friends; for a second {BEA17} turns toward him, smiling behind her mask","—"),
 (5,5,['H16'],"Fear grips {H16}: he steps back, turns on his heels and flees through the crowd","Trouillard."),
 (6,6,['H16'],"Outside the party hall at night, {H16} alone against a wall, the music muffled behind the door, eyes closed","Exilé à deux mètres de mon désir, par ma seule faute."),
 (7,8,['H16'],"Last day of school before summer: {H16} watches the classroom empty out, chairs turned over on the desks, summer light","La plus belle année de ma vie fut celle où je commençai à la perdre. (À suivre…)"),
])
EP[9] = ("La Voix de la Nuit", [
 (1,6,['H16'],"2 am in a hot summer night: {H16} lies awake in the dark, eyes open on the ceiling, sheets pushed away","L'été de mes seize ans. Je ne dormais plus."),
 (2,5,[],"Close-up of an old radio on a bedside table, its dial glowing amber, the volume turned very low","CSK. Lundi soir, de neuf heures à onze heures."),
 (3,6,[],"A radio studio at night seen through glass: a microphone, an ON AIR light, a silhouetted host speaking (no face visible)","(CSK) D'abord l'insomnie. Puis l'incapacité à penser à autre chose…"),
 (4,6,['H16'],"{H16} sits up in bed, listening to the radio, holding his breath as he recognises himself","Il parlait de moi."),
 (5,8,[],"Dreamy montage: a dress colour glimpsed in a street, a few notes of music, a scent in the air, all dissolving into the memory of a girl's silhouette","(CSK) On ne choisit pas qui on aime. On choisit seulement ce qu'on fait de cet amour."),
 (6,5,['H16'],"{H16} lies back, the radio glowing beside him, a lonely smile; city lights through the window","On ne demande pas toujours à être guéri. Parfois, seulement à ne pas être seul."),
 (7,5,['H'],"Hard cut to the present: {H} pushes a shopping cart through a bright supermarket, distracted","(À suivre…)"),
])
EP[10] = ("Le Supermarché", [
 (1,6,['H'],"{H} pushes a cart down a supermarket aisle under neon light, reaches for a product","—"),
 (2,6,['H','BEA'],"{H} freezes: at the end of the aisle, {BEA} looks at the shelves; the sounds of the shop fade, the colours pale around her, she alone stays sharp","Les bruits du magasin s'assourdirent. Elle seule restait nette."),
 (3,5,['H'],"Close-up of {H}: heartbeat, his lips parting; he takes one step forward","Je fis un pas."),
 (4,6,['BEAMERE','BEA'],"At that exact moment {BEAMERE} appears between them, takes {BEA} gently but firmly by the arm and leads her toward the clothing section","Sa mère. Surgie au moment exact de mon pas."),
 (5,8,['BEA','H'],"Before disappearing at the corner of the aisle, {BEA} turns back; their eyes meet for one second; slow motion","Nos regards se croisèrent. Un seul instant."),
 (6,5,['H'],"{H} alone in the aisle, the noise of the supermarket coming back, an ordinary life around him","Le seul obstacle qui comptait vraiment, c'était moi."),
 (7,4,[],"Black frame with a heartbeat fading","(À suivre…)"),
])
EP[11] = ("Le Mercredi Soir", [
 (1,6,['H16'],"Last year of high school, a new classroom, unfamiliar faces; {H16} at his desk","—"),
 (2,6,['SAFAA','H16'],"School canteen at noon: {SAFAA} leans toward {H16} with enthusiasm, speaking","(Safaa) Tu connais la nouvelle de l'an dernier ? Elle est dans mon groupe de sciences."),
 (3,5,['H16'],"Wednesday evening, {H16} climbs a building stairway ten minutes early, heart beating","Ce soir-là, pour ce rendez-vous-là, j'étais en avance."),
 (4,8,['BEA17','SAFAA','H16'],"A living room turned into a study room: {BEA17} already at the table with notebooks in a colour code (blue definitions, red formulas, green examples); {SAFAA} introduces {H16}","(Safaa) Ah, H ! Tu la connais ? — (H) De vue."),
 (5,6,['BEA17','H16'],"Revising together: {BEA17} asks {H16} to explain a passage; he explains, she listens closely, head tilted","(Béa) Attends, j'ai pas compris. Explique-moi depuis le début."),
 (6,5,['BEA17','H16'],"Close-up: passing a pen, the fingers of {BEA17} brush the hand of {H16}; a second of stillness","—"),
 (7,8,['H16'],"Night, {H16} at his desk writes in a dark red notebook by lamplight, the page titled Cahier rouge","Ce n'était pas une lettre qu'elle lirait. (À suivre…)"),
])
EP[12] = ("Les Cafés de la Ville Rouge", [
 (1,6,['BEA17','H16'],"A small café terrace on the heights of Guéliz facing the ochre ramparts at sunset; {BEA17} and {H16} sit at a formica table, mint tea and black coffee","Nous avions notre café préféré."),
 (2,6,['BEA17','H16'],"{BEA17} asks a question looking straight at {H16}, lips moving","(Béa) C'est quoi, pour toi, réussir ? Pas dans les études. Dans la vie."),
 (3,6,['BEA17'],"Close-up of {BEA17} answering, eyes on the ramparts, serious","(Béa) Réussir, c'est ne pas décevoir ma mère. Elle a beaucoup sacrifié."),
 (4,5,['H16'],"Close-up of {H16} answering gently","(H) Tu ne la décevras pas."),
 (5,5,[],"An old waiter brings a black coffee and a mint tea without being asked and slips away discreetly","—"),
 (6,8,['BEA17','H16'],"Sunset over the red ramparts; the two teenagers talk for hours, the tea going cold, the light turning rose","On ne sait jamais qu'on vit le meilleur quand on le vit. (À suivre…)"),
])
EP[13] = ("Le Baiser", [
 (1,6,['H16'],"Night revisions: {H16} falls asleep on his books under a lamp","—"),
 (2,6,['BEA17','H16'],"Dream: a bedroom with midnight-blue walls, {BEA17} and {H16} share a lunch on the floor, laughing; a slow old song","Dans ce rêve, je l'avais invitée chez moi."),
 (3,8,['BEA17','H16'],"Dream: they dance slowly in the blue bedroom, dreamy glow","—"),
 (4,5,['BEA17','H16'],"Dream: {H16} leans in and kisses {BEA17}; she slaps him, but her eyes say something else","—"),
 (5,5,['BEA17'],"Dream: close-up of {BEA17}, troubled, explaining herself softly","(Béa) C'est la première fois… je ne fais jamais ça."),
 (6,5,['H16'],"The blue fades to white: {H16} wakes up in a crumpled bed, a voice calling him","« H… Réveille-toi ! » (À suivre…)"),
])
EP[14] = ("L'Adieu sans Nom", [
 (1,6,['BEA17'],"Final exam revisions: {BEA17} works three hours straight with monk-like focus, colour-coded index cards around her","—"),
 (2,8,['BEA17','H16'],"School courtyard bench: {BEA17} and {H16} talk philosophy, she smiles and speaks","(Béa) Tu as une philosophie camusienne sans le savoir. Moi, je suis stoïcienne."),
 (3,5,['H16'],"{H16} answers with a sad smile","(H) J'aurais dû faire beaucoup de choses."),
 (4,6,['H16','BEA17'],"Exam hall, rows of desks, silence; {H16} glances at {BEA17} a few rows away","—"),
 (5,6,['H16','BEA17'],"End of the last exam, students scattering; {H16} opens his mouth to speak to {BEA17}, then says nothing as she waves goodbye","Je me disais : c'est maintenant, dis-le-lui. Et je ne disais rien."),
 (6,6,['BEA17'],"A train platform: {BEA17} boards a train; the train leaves","Je l'avais regardée partir comme on regarde partir un train qu'on a décidé de ne pas prendre."),
 (7,5,['H16'],"{H16} reads an admission letter: not Casablanca","Elle partit en emportant, sans le savoir, un fragment de moi. (À suivre…)"),
])
EP[15] = ("L'Exil", [
 (1,6,['H19'],"{H19} arrives in a grey rainy northern city with a suitcase, wet streets without colour","Une ville sans odeur."),
 (2,6,['H19'],"A 12 m² student room: a bed, a desk, a hot plate, a window facing a wall; {H19} eats standing in front of his laptop","—"),
 (3,6,['H19'],"A student residence corridor at night, friends laughing, a young poet (Jorge) reading a poem on a sheet of paper","—"),
 (4,6,['H19'],"Exam results posted on a wall: {H19} finds his name, failed; he stands still","Ma passivité m'avait coûté Béa ; elle allait me coûter une année."),
 (5,8,['H19'],"6 am, {H19} runs alone in the rain through empty streets, determined","—"),
 (6,6,['H19'],"End of summer: {H19} answers a phone call, then stays still with relief","Admis. (À suivre…)"),
])
EP[16] = ("N.", [
 (1,6,['N','H19'],"A crowded student canteen on a rainy day, wet coats; {N} sits down across from {H19} at the only free seat and reads without looking at him","—"),
 (2,6,['N','H19'],"Without raising her eyes from her page, {N} speaks; {H19} looks up from his Dostoevsky paperback","(N.) Tu lis Dostoïevski ?"),
 (3,8,['N','H19'],"{N} and {H19} walk side by side in the rain with their hoods up, talking and laughing","—"),
 (4,6,['N','H19'],"A university library: {N} and {H19} study side by side, she leans on his shoulder","—"),
 (5,6,['N','H19'],"A rainy evening by a window: {N} looks at {H19} with tender lucidity and speaks","(N.) Y'a quelqu'un d'autre. Pas quelqu'un de présent."),
 (6,6,['N','H19'],"{N} leaves; at the door she turns back","(N.) Prends soin de toi, H. — (H) Toi aussi, N. Vraiment. (À suivre…)"),
])
EP[17] = ("Les Cent Buts", [
 (1,6,['H19'],"Spring, 6 am: {H19} stands at his window above the sleeping roofs of the city, the first light rising","Ce fut une évolution lente, presque invisible."),
 (2,6,['H19'],"{H19} opens a dark red notebook on his desk and starts writing a list","Cent buts à atteindre. Pas des résolutions. Des engagements."),
 (3,6,[],"Close-up of the notebook page, a pen writing numbered lines in French handwriting","—"),
 (4,8,[],"Extreme close-up on one handwritten line in the red notebook: « But n° 10 — Chercher l'amour de ma vie. Peut-être Béa. »","But n° 10 — Chercher l'amour de ma vie. Peut-être Béa. (À suivre…)"),
])
EP[18] = ("Le Festival", [
 (1,6,['H','KALL','ZED'],"Night festival of sacred and Sufi music in the medina: Gnawa musicians with iron castanets, crowds, lanterns; {H}, {KALL} and {ZED} with two friends","—"),
 (2,6,['H'],"{H} suddenly turns around, sensing something in the crowd","—"),
 (3,6,['H'],"About thirty metres away in the crowd, a tall young woman with dark curly hair walks away, slightly leaning forward; seen from behind only, out of focus; {H} stares","Grande. Les cheveux sombres. Et surtout cette démarche."),
 (4,5,['KALL','H'],"{H} steps forward; {KALL} catches his arm, reads his face, then lets go","La vraie amitié, c'est parfois savoir quand il faut lâcher le bras."),
 (5,8,['H'],"{H} pushes through the crowd searching every face, the drums continuing; the silhouette has vanished","Je cherchai pendant vingt minutes. En vain."),
 (6,6,['H'],"Night, {H} sitting on his bed in the dark, his face lit by his phone screen as he types a name","Cette nuit-là, pour la première fois, je décidai d'agir. (À suivre…)"),
])
EP[19] = ("Les Confettis", [
 (1,5,[],"Close-up of a phone screen: a half-private social profile whose picture is a sea horizon under a light that is not Marrakech's","—"),
 (2,6,['H'],"{H} scrolls slowly, his face lit by the screen","Elle vivait dans le sud de la France, sous un autre ciel."),
 (3,8,['BEA'],"A photo comes alive: {BEA} in a simple white dress in front of a French town hall, confetti in her hair, smiling next to a man in a navy suit (seen from behind)","Des confettis dans les cheveux de Béa."),
 (4,8,['H'],"{H} sits on the edge of his bed in the dark under the green painting, still, letting the storm pass through him","D'abord, la douleur. Puis… du soulagement."),
 (5,6,['ANIS'],"{ANIS} on the phone at night, his voice trembling with joy, lips moving","(Anis) Elle a répondu. Elle m'a dit : « Je le savais. »"),
 (6,6,['H'],"{H} smiles with tears in his eyes, phone to his ear","Combien de bonheurs meurent, non pas refusés, mais jamais demandés ? (À suivre…)"),
])
EP[20] = ("Le Fragment Resté en Moi", [
 (1,6,['H'],"Marrakech at 6 am: white smoke rising straight from bakery ovens, empty streets; {H} walks slowly, looking","—"),
 (2,6,['H','PERE'],"{H} finds an old cardboard box with six cassette tapes; {PERE} hands him his old 1990s cassette player","Je retrouvai les cassettes."),
 (3,6,['H'],"{H} listens to a crackling tape with his eyes closed","« Approche-toi de moi… »"),
 (4,8,['H'],"A reading and writing workshop in a working-class neighbourhood: {H} with curious children, books and notebooks","La meilleure façon de se retrouver, c'est de faire quelque chose pour quelqu'un d'autre."),
 (5,6,['H'],"{H} and the children plant a young tree together","Plantez l'arbre de votre vie."),
 (6,6,['H'],"6 am, {H} writes at a desk by the window as the house sleeps","On n'enterre pas ce qu'on écrit : on le sauve."),
 (7,6,['PERE'],"{PERE} waters the peach tree in the morning garden","L'amour est une eau qu'on verse tous les jours, sans bruit."),
 (8,8,['H'],"{H} on a rooftop at dawn above Marrakech, the Koutoubia in the distance, peaceful; slow pull back","Béa n'est pas restée. Mais son effet demeure. — L'Effet d'Amour"),
])
