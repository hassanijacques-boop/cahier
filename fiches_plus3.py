# -*- coding: utf-8 -*-
"""Fiches supplémentaires — CM2 (+15)."""

F7 = []
def f(matiere, domaine, titre, memo, exos, defi, corrige):
    F7.append({"id": "z%d" % (len(F7)+1), "niveau": "CM2", "matiere": matiere,
               "domaine": domaine, "titre": titre, "memo": memo, "exos": exos,
               "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}

f("Français","Conjugaison","Le présent de l'indicatif",
 ["Le présent exprime ce qui se passe maintenant, ou une vérité générale.",
  "Terminaisons du 1er groupe : -e, -es, -e, -ons, -ez, -ent.",
  "Irréguliers : être, avoir, aller, faire, prendre, venir."],
 [E("Conjugue au présent.", "a) je (parler) ......... b) nous (finir) ......... c) ils (prendre) ........."),
  E("Complète.", "a) Elle (aller) ......... à l'école. b) Nous (faire) ......... du sport."),
  E("Transforme au présent.", "« Hier, il est venu. » → Aujourd'hui, .......")],
 "Écris trois phrases au présent sur ta journée.", ["1. a) je parle — b) nous finissons — c) ils prennent", "2. a) va — b) faisons", "3. Aujourd'hui, il vient.", "DÉFI. Vérifier les terminaisons."])

f("Français","Orthographe","Les homophones ou / où",
 ["ou : exprime un choix (ou bien).", "où : indique un lieu ou une question.", "Test : si on peut dire « ou bien », c'est ou."],
 [E("Complète avec ou ou où.", "a) Tu veux du thé ..... du café ? b) ..... es-tu ? c) La ville ..... je suis né."),
  E("Corrige.", "« Ou vas-tu ? » → ......."),
  E("Explique le test.", "")],
 "Écris trois phrases contenant à la fois ou et où.", ["1. a) ou — b) Où — c) où", "2. « Où vas-tu ? »", "3. Si on peut dire « ou bien », on écrit ou.", "DÉFI. Vérifier le test."])

f("Français","Grammaire","Les adverbes",
 ["L'adverbe modifie un verbe, un adjectif ou un autre adverbe.",
  "Beaucoup se terminent en -ment : rapidement, doucement.",
  "Il est invariable."],
 [E("Souligne les adverbes.", "a) Il répond calmement. b) Elle court très vite. c) Nous mangeons trop."),
  E("Forme l'adverbe.", "a) lent → ....... b) vrai → ....... c) prudent → ......." ),
  E("Accorde-t-on l'adverbe ?", "")],
 "Écris un paragraphe de trois phrases avec trois adverbes en -ment.", ["1. a) calmement — b) très, vite — c) trop", "2. a) lentement — b) vraiment — c) prudemment", "3. Non, il est invariable.", "DÉFI. Vérifier l'invariabilité."])

f("Français","Grammaire","L'attribut du sujet",
 ["L'attribut du sujet donne une qualité du sujet, après un verbe d'état.",
  "Verbes d'état : être, paraître, sembler, devenir, rester, avoir l'air.",
  "Il s'accorde avec le sujet : Elle est grande."],
 [E("Souligne l'attribut du sujet.", "a) Le ciel est bleu. b) Elle semble fatiguée. c) Il devient médecin."),
  E("Accorde l'attribut.", "a) Les enfants sont (content) ......... b) Elle est (heureux) ........."),
  E("Quels verbes introduisent un attribut ? Cite-en trois.", "")],
 "Écris trois phrases avec un attribut du sujet et trois verbes d'état différents.", ["1. a) bleu — b) fatiguée — c) médecin", "2. a) contents — b) heureuse", "3. être, sembler, devenir (ou autres).", "DÉFI. Vérifier l'accord."])

f("Maths","Numération","Comparer et ranger les décimaux",
 ["On compare d'abord la partie entière, puis les dixièmes, puis les centièmes.",
  "3,5 > 3,45 car 3,50 > 3,45.",
  "Ajouter des zéros à droite ne change pas le nombre."],
 [E("Compare avec > ou <.", "a) 4,5 ..... 4,45 b) 7,08 ..... 7,8 c) 6,70 ..... 6,7"),
  E("Range du plus petit au plus grand.", "3,2 – 3,02 – 3,22 – 3,12"),
  E("Écris un nombre entre 5 et 6 avec deux décimales.", "")],
 "Trouve trois nombres décimaux compris entre 2,5 et 2,6.", ["1. a) 4,5 > 4,45 — b) 7,08 < 7,8 — c) 6,70 = 6,7", "2. 3,02 – 3,12 – 3,2 – 3,22", "3. Exemple : 5,47.", "DÉFI. Exemples : 2,51 ; 2,55 ; 2,59."])

f("Maths","Calcul","Multiplier par 10, 100, 1000",
 ["Multiplier par 10 décale la virgule d'un rang vers la droite.",
  "Par 100 : deux rangs. Par 1000 : trois rangs.",
  "On ajoute des zéros si nécessaire : 4 × 100 = 400."],
 [E("Calcule.", "a) 4,5 × 10 = ....... b) 3,2 × 100 = ....... c) 0,7 × 1000 = ......." ),
  E("Calcule.", "a) 25 × 10 = ....... b) 8,04 × 100 = ......." ),
  E("Que se passe-t-il pour ÷ 10 ?", "")],
 "Un paquet de riz pèse 2,5 kg. Combien pèsent 100 paquets ?", ["1. a) 45 — b) 320 — c) 700", "2. a) 250 — b) 804", "3. La virgule se décale vers la gauche.", "DÉFI. 2,5 × 100 = 250 kg."])

f("Maths","Mesures","Vitesse, distance, durée",
 ["Formule : distance = vitesse × temps.",
  "Vitesse = distance ÷ temps. Temps = distance ÷ vitesse.",
  "Unités : km/h, m/s, minutes, heures."],
 [E("Calcule la distance.", "a) 60 km/h pendant 3 h → ....... km b) 80 km/h pendant 2 h → ....... km"),
  E("Calcule la durée.", "Un trajet de 240 km à 80 km/h → ....... h"),
  E("Calcule la vitesse.", "150 km en 3 h → ....... km/h")],
 "Un cycliste roule à 15 km/h pendant 20 minutes. Quelle distance parcourt-il ?", ["1. a) 180 km — b) 160 km", "2. 3 h", "3. 50 km/h", "DÉFI. 20 min = 1/3 d'heure ; 15 ÷ 3 = 5 km."])

f("Maths","Géométrie","Le cercle et le disque",
 ["Le cercle est le contour ; le disque est la surface.",
  "Rayon = du centre au bord. Diamètre = 2 × rayon.",
  "La circonférence = 2 × π × rayon (π ≈ 3,14)."],
 [E("Complète.", "a) rayon 5 cm → diamètre ....... b) diamètre 14 cm → rayon ......." ),
  E("Calcule la circonférence d'un cercle de 3 cm de rayon (π ≈ 3,14).", ""),
  E("Différence entre cercle et disque ?", "")],
 "Trace un cercle de 4 cm de rayon et calcule sa circonférence.", ["1. a) 10 cm — b) 7 cm", "2. 2 × 3,14 × 3 = 18,84 cm", "3. Le cercle est le contour, le disque la surface.", "DÉFI. 2 × 3,14 × 4 = 25,12 cm."])

f("Sciences","La Terre","Séismes et volcans",
 ["Les plaques tectoniques bougent et provoquent séismes et éruptions.",
  "Un séisme se mesure avec un sismographe (magnitude).",
  "Un tsunami est une vague géante provoquée par un séisme sous-marin."],
 [E("Explique ce qu'est une plaque tectonique.", ""),
  E("Quel instrument mesure les séismes ?", ""),
  E("Vrai ou faux ?", "a) Un tsunami peut suivre un séisme sous-marin. → ....... b) Les volcans sont répartis au hasard. → .......")],
 "Explique ce qui s'est passé au large de Mayotte en 2018-2019.", ["1. Un morceau de la croûte terrestre qui se déplace.", "2. Le sismographe.", "3. a) vrai — b) faux (aux frontières des plaques)", "DÉFI. Naissance du volcan sous-marin Fani Maoré, avec des milliers de séismes."])

f("Sciences","La Terre","Les roches et les sols",
 ["Trois familles : volcaniques (basalte), sédimentaires (calcaire), métamorphiques (marbre).",
  "Le sol se forme par l'altération des roches et l'humus.",
  "L'érosion use les roches sous l'effet de l'eau et du vent."],
 [E("Classe ces roches.", "basalte – calcaire – marbre → volcanique / sédimentaire / métamorphique"),
  E("Qu'est-ce que l'humus ?", ""),
  E("Cite deux agents d'érosion.", "")],
 "Observe une pierre de ton jardin et décris-la en trois phrases (couleur, grain, dureté).", ["1. basalte → volcanique · calcaire → sédimentaire · marbre → métamorphique", "2. La matière organique décomposée du sol.", "3. L'eau et le vent (aussi le gel).", "DÉFI. Vérifier la précision."])

f("Histoire","Le XIXe siècle","La révolution industrielle",
 ["Au XIXe siècle, les usines se développent grâce à la machine à vapeur.",
  "Le charbon et le fer sont les moteurs de cette révolution.",
  "Les paysans quittent les campagnes pour travailler en ville (exode rural)."],
 [E("Quelles énergies font tourner les usines au XIXe ?", ""),
  E("Qu'est-ce que l'exode rural ?", ""),
  E("Vrai ou faux ?", "a) Le travail des enfants était courant au XIXe. → ....... b) Le train se développe au XIXe. → .......")],
 "Compare la vie d'un paysan et celle d'un ouvrier d'usine en trois phrases.", ["1. Le charbon (machine à vapeur).", "2. Le départ des paysans vers les villes.", "3. a) vrai — b) vrai", "DÉFI. Vérifier la cohérence."])

f("Histoire","Les Temps modernes","Les grandes découvertes",
 ["Au XVe-XVIe siècle, les Européens explorent le monde.",
  "Colomb atteint l'Amérique en 1492 ; Magellan fait le tour du monde (1519-1522).",
  "Ces voyages bouleversent le commerce et les connaissances."],
 [E("Associe chaque explorateur à son exploit.", "Colomb – Magellan – Vasco de Gama → Amérique / tour du monde / Inde par la mer"),
  E("Quel instrument aide à s'orienter ?", ""),
  E("En quelle année Colomb atteint-il l'Amérique ?", "")],
 "Explique en trois phrases pourquoi ces voyages ont changé le monde.", ["1. Colomb → Amérique · Magellan → tour du monde · Vasco de Gama → Inde", "2. La boussole (et l'astrolabe).", "3. 1492.", "DÉFI. Échanges commerciaux, nouvelles cartes, colonisation."])

f("Géographie","Les territoires","Villes et campagnes",
 ["La ville concentre population, emplois et services.",
  "La campagne est un espace agricole et naturel.",
  "Les deux espaces sont liés : la ville dépend de la campagne pour se nourrir."],
 [E("Cite trois services qu'on trouve en ville et pas à la campagne.", ""),
  E("Quelles activités trouve-t-on à la campagne ?", ""),
  E("Vrai ou faux ?", "a) La population mondiale est majoritairement urbaine. → ....... b) La ville peut se passer de la campagne. → .......")],
 "Décris ta commune : est-elle plutôt rurale ou urbaine ? Justifie.", ["1. Hôpital, université, gare (ou autres).", "2. Agriculture, élevage, tourisme vert.", "3. a) vrai — b) faux", "DÉFI. Vérifier la justification par des exemples locaux."])

f("EMC","La solidarité","La solidarité internationale",
 ["Des ONG aident les populations en difficulté (santé, éducation, eau).",
  "L'aide humanitaire intervient lors des catastrophes.",
  "La solidarité peut aussi être locale : associations, entraide."],
 [E("Qu'est-ce qu'une ONG ?", ""),
  E("Cite deux domaines d'action humanitaire.", ""),
  E("Vrai ou faux ?", "a) La solidarité ne concerne que les pays riches. → ....... b) On peut être solidaire dans sa classe. → .......")],
 "Propose trois actions solidaires réalisables dans ton école.", ["1. Une organisation non gouvernementale, indépendante des États.", "2. Santé, éducation, eau, alimentation.", "3. a) faux — b) vrai", "DÉFI. Collecte, tutorat, nettoyage, don."])

f("EMC","Le monde","Les grandes organisations",
 ["L'ONU (1945) maintient la paix et protège les droits humains.",
  "L'UNESCO protège le patrimoine mondial.",
  "L'UNICEF protège les enfants."],
 [E("Que signifie ONU ?", ""),
  E("Associe.", "UNESCO – UNICEF → patrimoine / enfants"),
  E("Vrai ou faux ?", "a) L'ONU a été créée en 1945. → ....... b) L'UNICEF s'occupe du patrimoine. → .......")],
 "Cite un site protégé par l'UNESCO que tu aimerais visiter.", ["1. Organisation des Nations unies.", "2. UNESCO → patrimoine · UNICEF → enfants", "3. a) vrai — b) faux", "DÉFI. Réponse libre, justifiée."])
