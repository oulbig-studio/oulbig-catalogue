import json, sys
E = json.load(open('data/episodes.json'))
T = ["Chemise en lin blanche (tenue de l'épisode 1, déjà tournée)", "Surchemise olive sur t-shirt blanc (épisode 2, déjà tournée)",
     "Pull col rond bleu marine", "Chemise en jean délavé, manches retroussées", "Polo en maille crème", "Veste légère beige sur t-shirt noir",
     "Chemise col mao blanche", "Sweat gris chiné", "Chemise bordeaux unie", "Pull camionneur vert sapin", "Chemise oxford bleu ciel",
     "Cardigan sable sur t-shirt blanc", "Gilet sans manches matelassé noir sur chemise grise", "Chemise à petits carreaux bleus", "Pull col camionneur gris clair", "Chemise en lin sable", "Veste en jean sur t-shirt blanc", "Polo bleu pétrole", "Chemise blanche à col boutonné", "Sweat zippé bleu marine", "Chemise terracotta", "Pull fin anthracite", "Chemise verte forêt", "Gilet en maille beige sur chemise blanche", "Overshirt en velours brun", "Tunique moderne (gandoura courte) gris perle", "Chemise rayée bleu et blanc"]
F = ["Tenue de l'épisode 1 (déjà tournée)", "Polo camel (épisode 2, déjà tourné)", "Pull col roulé noir", "Chemise blanche et blazer bleu marine",
     "Cardigan gris anthracite sur t-shirt blanc", "Chemise bleu ciel, col ouvert", "Polo vert sapin", "Pull torsadé beige", "Chemise à fines rayures bleues",
     "Veste en velours côtelé marron sur pull crème", "Chemise noire", "Pull col V bordeaux sur chemise blanche", "Surchemise kaki", "Chemise en lin blanche", "Pull col rond gris chiné", "Blazer camel sur t-shirt noir", "Chemise bleu marine", "Pull à col zippé vert bouteille", "Chemise en jean claire", "Cardigan marine sur chemise blanche", "Polo bordeaux", "Chemise en flanelle grise", "Pull torsadé bleu ciel", "Veste de costume grise sans cravate", "Chemise vichy bleue", "Pull crème à col cheminée", "Chemise moutarde"]
S = ["Tenue de l'épisode 1 (déjà tournée)", "Pull bleu marine (épisode 2, déjà tourné)", "T-shirt noir et surchemise anthracite", "Sweat à capuche gris foncé",
     "Chemise oxford blanche", "Pull col roulé bordeaux", "Bomber noir sur t-shirt gris", "Henley vert olive", "Chemise en denim brut", "Polo noir",
     "Pull crème col rond", "Veste zippée bleu nuit", "Chemise anthracite boutonnée", "Pull gris clair à col rond", "Veste en cuir marron sur t-shirt noir", "Chemise bleu acier", "Sweat noir col rond", "Cardigan anthracite sur t-shirt blanc", "Chemise en lin noire", "Polo bleu marine", "Pull vert forêt", "Chemise en flanelle bordeaux", "Veste matelassée olive", "T-shirt gris chiné et blazer noir", "Pull col roulé camel", "Chemise kaki", "Surchemise grise sur t-shirt blanc"]
LIGHT = ["fin d'après-midi, lumière dorée", "soirée, lampes chaudes allumées", "matin clair, lumière douce", "nuit, ambiance tamisée", "après-midi lumineux"]
PROPS = {"charisme, écoute":"deux tasses de thé", "volonté, changement":"carnet ouvert et stylo", "habitudes du quotidien":"liste manuscrite sur le bureau",
 "plan de six jours":"calendrier de bureau", "courage, nouveauté":"sac à dos et carte pliée", "conversation":"deux fauteuils face à face",
 "temps, priorités":"sablier et montre", "lecture":"pile de livres", "micro-habitudes":"petite plante en pot", "argent, épargne":"tirelire et carnet de comptes",
 "passer à l'action":"chaussures de course au sol", "présence":"tasse de thé fumante", "tournants de vie":"vieilles photos encadrées",
 "transformation":"miroir rond au mur", "amour, relations":"lettre manuscrite", "apparences, essentiel":"vitrine d'objets brillants en arrière-plan",
 "bonheur":"bouquet de fleurs fraîches", "transmission, bâtir":"maquette d'architecture et livres d'histoire", "bilan honnête":"carnet de bilan ouvert",
 "art de vivre":"théière et pâtisseries", "conscience":"bougie allumée", "libération":"cadenas ouvert posé sur le bureau", "pensée":"tableau de notes",
 "obstacles":"photo de montagne encadrée", "direction, choix":"boussole sur le bureau", "but écrit":"feuille avec un but écrit à la main", "attention, écrans":"téléphone retourné face contre la table"}
def rows(lst, show):
    out = []
    for i, e in enumerate(E):
        tenue = lst[i] if i < len(lst) else lst[2 + (i - 2) % (len(lst) - 2)]
        out.append([e['n'], e[show], tenue, f"{LIGHT[i % 5]} ; accessoire : {PROPS[e['theme']]}"])
    return out
blocks = []
blocks += [{"h1": "1. Budget HeyGen : temps et argent"},
 {"p": "Base de calcul : le coût mesuré sur nos rendus (Avatar IV en photo) est de 20 crédits par minute d'avatar, ce qui correspond au tarif annoncé par HeyGen. Les durées viennent des audios du Drive (L'Étincelle : 25 épisodes restants, 151,6 min). The Spark est estimé à la même durée (+4 %). Les épisodes darija restants (25) sont estimés à 3,5 min chacun."},
 {"table": {"cols": [3400, 1700, 1800, 1700, 1300], "head": ["Série (épisodes restants)", "Minutes totales", "Avatar en mode mixte (30 %)", "Crédits mixte", "Crédits 100 % avatar"],
   "rows": [["L'Étincelle (3 à 26, + 25B)", "151,6", "45,5 min", "≈ 910", "≈ 3 030"], ["The Spark (même liste)", "≈ 157,6", "47,3 min", "≈ 950", "≈ 3 150"],
            ["لمحة بالدارجة (3 à 26, + 25B)", "≈ 87,5", "26,3 min", "≈ 525", "≈ 1 750"], ["Total (+10 % de reprises et images)", "≈ 397", "≈ 119 min", "≈ 2 600", "≈ 8 700"]]}},
 {"h3": "Ce que donne chaque abonnement"},
 {"table": {"cols": [2500, 1500, 1700, 2100, 2100], "head": ["Abonnement", "Prix / mois", "Crédits / mois", "Mode mixte partout (≈ 2 600 cr.)", "Darija 100 % avatar, FR/EN mixte (≈ 4 000 cr.)"],
   "rows": [["Creator", "29 $ (24 $ en annuel)", "600", "≈ 5 mois · ≈ 145 $", "≈ 7 mois · ≈ 205 $"],
            ["Pro (palier de base)", "49 $", "1 000", "≈ 3 mois · ≈ 147 $", "4 mois · ≈ 196 $"],
            ["Pro + Creator en alternance", "variable", "—", "Inutile : Pro couvre déjà le rythme", "—"]]}},
 {"h3": "Rythme possible par mois"},
 {"bullets": ["Un épisode moyen coûte ≈ 36 crédits en L'Étincelle, ≈ 38 en The Spark et ≈ 21 en darija (mode mixte), soit ≈ 95 crédits pour un épisode dans les trois langues.",
   "Creator (600 crédits) : ≈ 6 épisodes dans les trois langues par mois en mode mixte, ou ≈ 4 si la darija est 100 % avatar.",
   "Pro (1 000 crédits) : ≈ 10 épisodes dans les trois langues par mois en mode mixte, ou ≈ 7 si la darija est 100 % avatar.",
   "Recommandation : rester en Creator jusqu'au 29 décembre (26 crédits restants), puis passer en Pro pour 3 mois (≈ 147 $) : toute la saison est produite fin mars en mode mixte. Revenir ensuite en Creator pour les nouveaux épisodes.",
   "Le prix de Pro et ses paliers supérieurs se choisissent au paiement : vérifier la page tarifs HeyGen avant de valider."]},
 {"h3": "ElevenLabs (voix darija)"},
 {"bullets": ["Un épisode darija de 3 min consomme ≈ 2 200 à 2 600 caractères en Eleven v3.", "Solde actuel : ≈ 52 000 caractères (reliquat avant recharge), soit ≈ 20 épisodes darija.",
   "Les audios de L'Étincelle et de The Spark existent déjà sur le Drive : aucun coût ElevenLabs pour ces deux séries."]},
 {"pagebreak": True}, {"h1": "2. Plateaux"},
 {"table": {"cols": [2000, 4100, 4100], "head": ["Série", "Décor fixe", "Règles"], "rows": [
   ["لمحة بالدارجة (Talim)", "Salon marocain : mur en zellige vert et blanc, bibliothèque bois, lanterne, néon « لمحة », bureau en bois brut, micro sur bras articulé.", "Plus jamais d'écouteurs autour du cou (à partir de l'épisode 9). Thé à la menthe, café ou eau uniquement."],
   ["L'Étincelle (OULBIG, FR)", "Salon parisien haussmannien : moulures, grande fenêtre sur Paris, fauteuil vert, néon « L'Étincelle » visible, lampe laiton.", "Néon toujours dans le cadre de l'angle A. Café ou eau uniquement."],
   ["The Spark (OULBIG, EN)", "Studio sombre : mur acoustique noir, vinyles, fauteuil chesterfield marron, néon « THE SPARK », lumière orange.", "Jamais d'écouteurs autour du cou. Mug noir (café ou eau)."]]}},
 {"h3": "Trois caméras par épisode"},
 {"bullets": ["Angle A : plan rapproché face caméra (intro, conclusion, moments forts).", "Angle B : plan moyen de trois quarts, côté micro.", "Angle C : plan large qui montre le plateau entier.",
   "Montage : intro en A, puis rotation A → B → C après chaque chapitre ; les images Canva occupent environ 70 % du temps en mode mixte."]},
 {"h3": "Règles visuelles (toutes séries)"},
 {"bullets": ["Jamais de boisson alcoolisée, de verre à pied, de bar ou de bouteille ambiguë.", "Jamais de nudité ni de tenue suggestive.", "Une tenue différente à chaque épisode, gardée sur les trois angles."]},
 {"h3": "Prompt HeyGen à réutiliser (create_image, avec la photo de l'avatar et l'image du plateau en références)"},
 {"box": ["A single full-frame photograph, not a collage. [HOST] sits at the podcast desk of the [SET] set shown in the reference image, speaking into the boom microphone.",
          "He wears [TENUE]. Camera angle: [A: close-up facing camera | B: medium shot, three-quarter view | C: wide shot showing the whole set]. Lighting: [AMBIANCE].",
          "On the desk: [ACCESSOIRE] and a cup of tea or coffee. No alcohol, no wine glass. Same face as the reference photo. Photorealistic, 16:9."]},
 {"pagebreak": True}, {"h1": "3. Tenues et ambiance par épisode"},
 {"h2": "لمحة بالدارجة — Talim"}, {"table": {"cols": [700, 3600, 2900, 3000], "head": ["Ép.", "Titre", "Tenue", "Ambiance et accessoire"], "rows": rows(T, 'ar')}},
 {"pagebreak": True}, {"h2": "L'Étincelle — OULBIG"}, {"table": {"cols": [700, 3600, 2900, 3000], "head": ["Ép.", "Titre", "Tenue", "Ambiance et accessoire"], "rows": rows(F, 'fr')}},
 {"pagebreak": True}, {"h2": "The Spark — OULBIG (sans écouteurs)"}, {"table": {"cols": [700, 3600, 2900, 3000], "head": ["Ep.", "Title", "Outfit", "Ambiance et accessoire"], "rows": rows(S, 'en')}},
]
json.dump({"title": "Plan de production — saison 1", "subtitle": "لمحة بالدارجة · L'Étincelle · The Spark — budget HeyGen, plateaux, tenues par épisode", "footer": "OULBIG · Plan de production", "blocks": blocks}, open(sys.argv[1], 'w'), ensure_ascii=False)
