# -*- coding: utf-8 -*-
"""Fiches supplémentaires — CE2 (+15) et CM1 (+15)."""

F6 = []
def f(niveau, matiere, domaine, titre, memo, exos, defi, corrige):
    F6.append({"id": "y%d" % (len(F6)+1), "niveau": niveau, "matiere": matiere,
               "domaine": domaine, "titre": titre, "memo": memo, "exos": exos,
               "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}

# ═══════════ CE2 (+15) ═══════════
f("CE2","Français","Conjugaison","Le futur simple",
 ["Futur = infinitif + -ai, -as, -a, -ons, -ez, -ont.", "chanter → je chanterai. finir → je finirai.", "Irréguliers : être → serai, avoir → aurai, aller → irai."],
 [E("Conjugue au futur.", "a) je (chanter) ......... b) nous (finir) ......... c) ils (être) ........."),
  E("Mets au futur.", "« Il pleut sur la ville. » → ......."),
  E("Complète.", "a) Demain, tu (aller) ......... à l'école. b) Nous (avoir) ......... un test.")],
 "Écris trois phrases sur ce que tu feras pendant les vacances.", ["1. a) je chanterai — b) nous finirons — c) ils seront", "2. Il pleuvra sur la ville.", "3. a) tu iras — b) nous aurons", "DÉFI. Vérifier les terminaisons."])

f("CE2","Français","Grammaire","Les adverbes",
 ["L'adverbe modifie le sens du verbe : il court vite.", "Beaucoup d'adverbes en -ment : rapidement, lentement.", "Il est invariable : il ne s'accorde jamais."],
 [E("Souligne les adverbes.", "a) Il court rapidement. b) Elle parle doucement. c) Nous mangeons beaucoup."),
  E("Forme l'adverbe en -ment.", "a) lent → ....... b) heureux → ....... c) rapide → ......." ),
  E("L'adverbe s'accorde-t-il ?", "")],
 "Écris trois phrases avec trois adverbes différents.", ["1. a) rapidement — b) doucement — c) beaucoup", "2. a) lentement — b) heureusement — c) rapidement", "3. Non, il est invariable.", "DÉFI. Vérifier l'invariabilité."])

f("CE2","Français","Vocabulaire","Le dictionnaire",
 ["Les mots sont rangés par ordre alphabétique.", "Un article donne : le mot, sa classe, sa définition, un exemple.", "Les abréviations : n.m. (nom masculin), n.f. (nom féminin), v. (verbe)."],
 [E("Range ces mots dans l'ordre alphabétique.", "maison – arbre – zoo – livre"),
  E("Que signifie « n.f. » ?", ""),
  E("Cherche un mot qui vient juste après « chat » dans le dictionnaire.", "")],
 "Trouve dans un dictionnaire trois mots qui commencent par « é ».", ["1. arbre – livre – maison – zoo", "2. Nom féminin.", "3. château / chaud (accepter plusieurs).", "DÉFI. Vérifier l'ordre alphabétique."])

f("CE2","Français","Vocabulaire","Les mots génériques",
 ["Un mot générique englobe une catégorie : fruit → pomme, poire, cerise.", "Il permet d'éviter les répétitions.", "On peut aller du particulier au général."],
 [E("Trouve le mot générique.", "a) rose, tulipe, marguerite → ....... b) chaise, table, lit → ......." ),
  E("Donne trois mots de la catégorie « animal ».", ""),
  E("Quel est le mot générique de : voiture, vélo, bus ?", "")],
 "Trouve le mot générique de cinq objets de ta chambre.", ["1. a) fleur — b) meuble", "2. Chat, chien, cheval (ou autres).", "3. Véhicule (ou moyen de transport).", "DÉFI. Vérifier la cohérence."])

f("CE2","Maths","Numération","Les nombres ordinaux",
 ["Les ordinaux indiquent un rang : premier, deuxième, troisième…", "On les abrège : 1er, 2e, 3e.", "Ils servent à ordonner."],
 [E("Écris en toutes lettres.", "a) 1er → ....... b) 5e → ....... c) 10e → ......." ),
  E("Quel ordinal vient après le neuvième ?", ""),
  E("À quel rang est la lettre C dans l'alphabet ?", "")],
 "Écris ton rang dans la liste alphabétique de ta classe.", ["1. a) premier — b) cinquième — c) dixième", "2. Le dixième.", "3. Troisième.", "DÉFI. Vérifier le comptage."])

f("CE2","Maths","Calcul","La soustraction posée",
 ["On aligne les chiffres de même rang.", "Si le chiffre du haut est plus petit, on emprunte une dizaine.", "On vérifie en additionnant le résultat et le nombre enlevé."],
 [E("Pose et effectue.", "a) 503 − 148 = b) 720 − 356 ="),
  E("Pose et effectue.", "a) 1 000 − 457 = b) 812 − 94 ="),
  E("Vérifie : 456 − 189 = 267. Est-ce juste ?", "")],
 "Invente une soustraction dont le résultat est 250.", ["1. a) 355 — b) 364", "2. a) 543 — b) 718", "3. Oui : 267 + 189 = 456.", "DÉFI. Exemple : 500 − 250 = 250."])

f("CE2","Maths","Géométrie","Le périmètre",
 ["Le périmètre est la longueur du contour.", "Carré : P = 4 × côté. Rectangle : P = (L + l) × 2.", "L'unité est le cm ou le m."],
 [E("Calcule le périmètre.", "a) carré de 6 cm → ....... b) rectangle 8 × 3 → ......." ),
  E("Un triangle a des côtés de 4, 5 et 6 cm. Quel est son périmètre ?", ""),
  E("Quelle différence entre périmètre et aire ?", "")],
 "Mesure le tour de ta table avec un mètre ruban.", ["1. a) 24 cm — b) 22 cm", "2. 15 cm.", "3. Le périmètre est le contour, l'aire la surface.", "DÉFI. Vérifier la mesure."])

f("CE2","Maths","Géométrie","Le cercle",
 ["Le cercle est l'ensemble des points à égale distance du centre.", "Le rayon relie le centre à un point du cercle.", "Le diamètre = 2 × le rayon."],
 [E("Complète.", "a) Si le rayon est 4 cm, le diamètre est ....... b) Si le diamètre est 10 cm, le rayon est ......." ),
  E("Avec quel instrument trace-t-on un cercle ?", ""),
  E("Combien de rayons peut-on tracer dans un cercle ?", "")],
 "Trace un cercle de 3 cm de rayon et marque son centre.", ["1. a) 8 cm — b) 5 cm", "2. Le compas.", "3. Une infinité.", "DÉFI. Vérifier le tracé."])

f("CE2","Sciences","La Terre","Les volcans",
 ["Un volcan est une montagne qui laisse sortir du magma.", "Le magma devient lave en sortant.", "Un volcan peut être endormi ou actif."],
 [E("Complète.", "a) La roche fondue sous terre s'appelle le ....... b) En surface, c'est la ......." ),
  E("Quel volcan domine la Sicile ?", ""),
  E("Que rejette un volcan en éruption ?", "")],
 "Cherche le nom d'un volcan proche de l'océan Indien.", ["1. a) magma — b) lave", "2. L'Etna.", "3. De la lave, des cendres et des gaz.", "DÉFI. Le Karthala (Comores), le Piton de la Fournaise (La Réunion)."])

f("CE2","Sciences","La Terre","Les séismes",
 ["Un séisme est un tremblement de terre causé par le mouvement des plaques.", "On le mesure avec un sismographe.", "Il peut provoquer des dégâts et des tsunamis."],
 [E("Que mesure un sismographe ?", ""),
  E("Vrai ou faux ?", "a) Les séismes viennent du mouvement des plaques. → ....... b) Un séisme peut provoquer un tsunami. → ......."),
  E("Que faire pendant un séisme ?", "")],
 "Explique pourquoi Mayotte a connu des séismes en 2018.", ["1. Les tremblements de terre.", "2. a) vrai — b) vrai", "3. S'abriter sous un meuble solide, puis sortir.", "DÉFI. À cause du volcan sous-marin Fani Maoré."])

f("CE2","Histoire","Le Moyen Âge","Les châteaux forts",
 ["Le château fort protège le seigneur et les habitants.", "Il a des remparts, un donjon, des fossés et un pont-levis.", "Il est construit sur une hauteur."],
 [E("Nomme trois parties d'un château fort.", ""),
  E("À quoi sert le pont-levis ?", ""),
  E("Vrai ou faux ?", "a) Les châteaux forts servaient de palais de plaisance. → ....... b) Ils protégeaient des attaques. → .......")],
 "Dessine un château fort et légende trois éléments.", ["1. Remparts, donjon, fossés (ou pont-levis).", "2. À empêcher l'entrée des ennemis.", "3. a) faux — b) vrai", "DÉFI. Vérifier les légendes."])

f("CE2","Géographie","L'Europe","Les pays voisins de la France",
 ["La France a huit pays frontaliers en métropole.", "Belgique, Luxembourg, Allemagne, Suisse, Italie, Espagne, Andorre, Monaco.", "La France partage aussi des frontières en outre-mer (Brésil, Suriname)."],
 [E("Cite quatre pays voisins de la France.", ""),
  E("Quel pays est au sud ?", "Belgique – Espagne – Allemagne"),
  E("Combien de pays frontaliers en métropole ?", "")],
 "Trouve le pays voisin de Mayotte le plus proche.", ["1. Belgique, Allemagne, Suisse, Italie, Espagne (ou autres).", "2. L'Espagne.", "3. Huit.", "DÉFI. Les Comores (Anjouan)."])

f("CE2","Géographie","La France","Les régions françaises",
 ["La France métropolitaine compte 13 régions.", "Chaque région a une capitale et des caractéristiques.", "Les DROM sont aussi des régions."],
 [E("Combien de régions en métropole ?", ""),
  E("Dans quelle région se trouve Mayotte ?", ""),
  E("Cite deux régions françaises.", "")],
 "Trouve trois spécialités d'une région française.", ["1. 13 régions.", "2. Mayotte est une région d'outre-mer (DROM).", "3. Bretagne, Provence, Occitanie (ou autres).", "DÉFI. Vérifier la pertinence."])

f("CE2","EMC","Les droits","Les droits de l'enfant",
 ["La Convention internationale des droits de l'enfant date de 1989.", "Elle protège : santé, éducation, protection, expression.", "Tous les enfants ont les mêmes droits."],
 [E("Cite trois droits de l'enfant.", ""),
  E("Vrai ou faux ?", "a) Tous les enfants ont droit à l'école. → ....... b) Les droits de l'enfant sont réservés à certains pays. → ......."),
  E("Que peut faire un enfant si ses droits ne sont pas respectés ?", "")],
 "Écris trois choses qui te semblent indispensables pour un enfant.", ["1. Être soigné, aller à l'école, être protégé.", "2. a) vrai — b) faux", "3. En parler à un adulte de confiance.", "DÉFI. Vérifier la cohérence."])

# ═══════════ CM1 (+15) ═══════════
f("CM1","Français","Conjugaison","L'imparfait",
 ["L'imparfait exprime une action longue, une habitude ou une description dans le passé.", "Terminaisons : -ais, -ais, -ait, -ions, -iez, -aient.", "chanter → je chantais."],
 [E("Conjugue à l'imparfait.", "a) je (chanter) ......... b) nous (finir) ......... c) ils (être) ........."),
  E("Mets à l'imparfait.", "« Les enfants jouent dans la cour. » → ......."),
  E("Complète.", "a) Quand j'étais petit, je (jouer) ......... dehors.")],
 "Raconte en trois phrases ce que tu faisais quand tu étais plus jeune.", ["1. a) je chantais — b) nous finissions — c) ils étaient", "2. Les enfants jouaient dans la cour.", "3. je jouais", "DÉFI. Vérifier les terminaisons."])

f("CM1","Français","Conjugaison","Le présent des verbes irréguliers",
 ["Certains verbes sont irréguliers au présent : être, avoir, aller, faire, prendre.", "être : je suis, tu es, il est, nous sommes, vous êtes, ils sont.", "aller : je vais, tu vas, il va, nous allons, vous allez, ils vont."],
 [E("Conjugue ÊTRE au présent.", ""),
  E("Conjugue ALLER au présent.", ""),
  E("Complète.", "a) Nous (faire) ......... nos devoirs. b) Ils (prendre) ......... le bus.")],
 "Écris trois phrases avec être, avoir et aller au présent.", ["1. je suis, tu es, il est, nous sommes, vous êtes, ils sont", "2. je vais, tu vas, il va, nous allons, vous allez, ils vont", "3. a) faisons — b) prennent", "DÉFI. Vérifier les formes."])

f("CM1","Français","Orthographe","Les homophones et/est",
 ["et relie deux mots : Paul et Marie.", "est est le verbe être : il est grand.", "Test : si on peut dire « était », c'est est."],
 [E("Complète avec et ou est.", "a) Le chat ..... noir. b) Paul ..... Marie jouent. c) Elle ..... partie. d) Un stylo ..... un cahier."),
  E("Corrige.", "« Il et parti. » → ......."),
  E("Explique le test.", "")],
 "Écris trois phrases contenant à la fois et et est.", ["1. a) est — b) et — c) est — d) et", "2. « Il est parti. »", "3. Si on peut dire « était », on écrit est.", "DÉFI. Vérifier le test."])

f("CM1","Français","Grammaire","Le complément du nom",
 ["Le complément du nom précise le nom, souvent avec « de » ou « à ».", "Exemple : la porte de la classe, un gâteau au chocolat.", "Il peut être supprimé."],
 [E("Souligne le complément du nom.", "a) la porte de la classe b) un gâteau au chocolat c) le livre de Marie"),
  E("Ajoute un complément du nom.", "a) une tarte ..... b) un cahier ....."),
  E("Peut-on supprimer le complément ?", "")],
 "Écris trois groupes nominaux avec des compléments du nom différents.", ["1. a) de la classe — b) au chocolat — c) de Marie", "2. a) aux pommes — b) de maths", "3. Oui, souvent : « la porte ».", "DÉFI. Vérifier la présence de « de » ou « à »."])

f("CM1","Maths","Numération","Comparer les fractions",
 ["Pour comparer des fractions de même dénominateur, on compare les numérateurs.", "3/4 > 1/4.", "Pour comparer à 1 : 5/4 > 1, 3/4 < 1."],
 [E("Compare avec > ou <.", "a) 3/4 ..... 1/4 b) 2/5 ..... 4/5 c) 5/4 ..... 1"),
  E("Range du plus petit au plus grand.", "1/2 – 1/4 – 3/4"),
  E("Quelle fraction est la plus grande : 2/3 ou 2/5 ?", "")],
 "Trouve une fraction plus grande que 1 et une plus petite que 1.", ["1. a) 3/4 > 1/4 — b) 2/5 < 4/5 — c) 5/4 > 1", "2. 1/4 < 1/2 < 3/4", "3. 2/3 (même numérateur, dénominateur plus petit).", "DÉFI. Exemples : 7/5 et 3/5."])

f("CM1","Maths","Calcul","Additionner des décimaux",
 ["On aligne les virgules.", "On complète avec des zéros si besoin : 3,5 + 2,25 = 3,50 + 2,25.", "On place la virgule au résultat."],
 [E("Pose et effectue.", "a) 12,5 + 7,25 = b) 8,4 + 0,75 ="),
  E("Pose et effectue.", "a) 45,6 − 12,35 ="),
  E("Calcule.", "a) 1,5 + 2,5 = ....... b) 0,25 + 0,75 = ......." )],
 "Un livre coûte 12,50 € et un cahier 3,75 €. Quel est le total ?", ["1. a) 19,75 — b) 9,15", "2. 33,25", "3. a) 4 — b) 1", "DÉFI. 12,50 + 3,75 = 16,25 €."])

f("CM1","Maths","Calcul","Multiplier à deux chiffres",
 ["On multiplie par les unités puis par les dizaines.", "On décale la deuxième ligne d'un rang.", "On additionne les deux résultats."],
 [E("Pose et effectue.", "a) 47 × 23 = b) 156 × 34 ="),
  E("Pose et effectue.", "a) 308 × 25 ="),
  E("Problème : 34 cartons de 24 bouteilles. Combien de bouteilles ?", "")],
 "Trouve deux nombres dont le produit est 480.", ["1. a) 1 081 — b) 5 304", "2. 7 700", "3. 34 × 24 = 816 bouteilles.", "DÉFI. Exemple : 24 × 20 = 480."])

f("CM1","Maths","Mesures","Les masses",
 ["Unités : g, kg, tonne. 1 kg = 1 000 g ; 1 tonne = 1 000 kg.", "On convertit avant de calculer.", "On utilise une balance pour mesurer."],
 [E("Convertis.", "a) 3 kg = ....... g b) 2 500 g = ....... kg ....... g"),
  E("Calcule.", "a) 500 g + 750 g = ....... g b) 3 kg − 500 g = ....... g"),
  E("Quelle unité pour un camion ?", "")],
 "Pèse trois objets de ta cuisine et écris leur masse.", ["1. a) 3 000 g — b) 2 kg 500 g", "2. a) 1 250 g — b) 2 500 g", "3. La tonne.", "DÉFI. Vérifier les mesures."])

f("CM1","Sciences","Le corps","La respiration",
 ["L'air entre par le nez ou la bouche, passe par la trachée et arrive aux poumons.", "Les poumons échangent l'oxygène contre du dioxyde de carbone.", "On respire environ 20 000 fois par jour."],
 [E("Remets dans l'ordre.", "poumons – nez – trachée – bouche"),
  E("Quel gaz rejetons-nous ?", ""),
  E("Pourquoi faut-il respirer par le nez ?", "")],
 "Compte tes respirations en une minute et compare avec un adulte.", ["1. nez/bouche → trachée → poumons", "2. Le dioxyde de carbone.", "3. Le nez filtre et réchauffe l'air.", "DÉFI. Environ 15-20 par minute pour un enfant."])

f("CM1","Sciences","La Terre","Le cycle de l'eau",
 ["L'eau s'évapore, forme des nuages, retombe en pluie et ruisselle.", "Le cycle est continu depuis des millions d'années.", "Le soleil est le moteur du cycle."],
 [E("Remets dans l'ordre.", "pluie – évaporation – nuages – ruissellement"),
  E("Qu'est-ce que la condensation ?", ""),
  E("Vrai ou faux ?", "a) L'eau disparaît quand elle s'évapore. → ....... b) Le soleil fait évaporer l'eau. → .......")],
 "Explique en trois phrases ce qui arrive à l'eau d'une flaque après la pluie.", ["1. évaporation → nuages → pluie → ruissellement", "2. Le passage de la vapeur à l'état liquide.", "3. a) faux (elle change d'état) — b) vrai", "DÉFI. Vérifier la cohérence."])

f("CM1","Histoire","La Renaissance","La Renaissance",
 ["La Renaissance est une période de renouveau artistique et scientifique (XVe-XVIe).", "Léonard de Vinci en est une figure majeure.", "L'imprimerie de Gutenberg diffuse les idées."],
 [E("Qui a inventé l'imprimerie en Europe ?", ""),
  E("Cite deux œuvres de Léonard de Vinci.", ""),
  E("Vrai ou faux ?", "a) La Renaissance commence au XVe siècle. → ....... b) L'imprimerie freine la diffusion des idées. → .......")],
 "Explique pourquoi l'imprimerie a changé le monde.", ["1. Gutenberg.", "2. La Joconde, La Cène (ou autres).", "3. a) vrai — b) faux", "DÉFI. Les livres sont copiés plus vite et circulent plus loin."])

f("CM1","Géographie","Les littoraux","Les littoraux",
 ["Un littoral est la zone entre terre et mer.", "Il peut être aménagé pour le tourisme ou la pêche.", "Les littoraux sont menacés par l'érosion et la pollution."],
 [E("Qu'est-ce qu'un littoral ?", ""),
  E("Cite deux activités humaines sur le littoral.", ""),
  E("Pourquoi le littoral est-il fragile ?", "")],
 "Décris le littoral de Mayotte en trois phrases.", ["1. La zone de contact entre la terre et la mer.", "2. Pêche, tourisme, commerce portuaire.", "3. Érosion, pollution, bétonisation.", "DÉFI. Vérifier la cohérence."])

f("CM1","EMC","La sécurité","La sécurité au quotidien",
 ["La sécurité protège les personnes et les biens.", "Les numéros d'urgence : 15, 17, 18, 112.", "Chacun doit respecter les consignes."],
 [E("Associe.", "15 – 17 – 18 – 112 → police / pompiers / SAMU / numéro européen"),
  E("Que faire en cas d'incendie à l'école ?", ""),
  E("Vrai ou faux ?", "a) Le 112 fonctionne dans toute l'Europe. → ....... b) Il faut courir partout en cas d'incendie. → .......")],
 "Explique pourquoi il faut garder les couloirs de l'école dégagés.", ["1. 15 = SAMU · 17 = police · 18 = pompiers · 112 = européen", "2. Suivre les consignes, se ranger, sortir calmement.", "3. a) vrai — b) faux", "DÉFI. Préserver les secours et la circulation."])

f("CM1","EMC","Le harcèlement","Le harcèlement à l'école",
 ["Le harcèlement est une violence répétée qui fait souffrir.", "Il peut être verbal, physique ou en ligne.", "On doit en parler et ne jamais rester seul."],
 [E("Définis le harcèlement en une phrase.", ""),
  E("Que faire si tu es témoin ?", ""),
  E("Cite trois formes de harcèlement.", "")],
 "Explique pourquoi un silence peut aggraver le harcèlement.", ["1. Des violences répétées qui humilient ou blessent.", "2. En parler à un adulte, soutenir la victime.", "3. Moqueries, coups, cyberharcèlement.", "DÉFI. La victime se sent isolée, le harceleur se croit autorisé."])
