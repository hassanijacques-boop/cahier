# -*- coding: utf-8 -*-
"""Fiches « Résolution de problèmes » — CE1 à CM2, méthode pas à pas."""

F8 = []
def f(niveau, titre, memo, exos, defi, corrige):
    F8.append({"id": "p%d" % (len(F8)+1), "niveau": niveau, "matiere": "Problèmes",
               "domaine": "Résolution", "titre": titre, "memo": memo,
               "exos": exos, "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}
ETAPES = ("1) De quoi parle le problème ?  2) Que cherche-t-on ?  3) Quels nombres sont utiles ?  "
          "4) Quelle opération ?  5) Calcul, phrase réponse, vérification.")

# ═══════════ CE1 ═══════════
f("CE1","Chercher le tout",
 ["Pour trouver le tout, on ajoute les parties.", "Recopie toujours la question avant de calculer.", "Termine par une phrase : « Il y a ... »"],
 [E("Résous en suivant les 5 étapes.", "Léa a 24 billes. Tom en a 18. Combien ont-ils de billes ensemble ?", ETAPES),
  E("Résous en suivant les 5 étapes.", "Dans la cour, il y a 15 filles et 12 garçons. Combien d'enfants en tout ?", ETAPES)],
 "Invente un problème où il faut ajouter 27 et 15.",
 ["1) Des billes. 2) Le total. 3) 24 et 18. 4) Une addition. 5) 24 + 18 = 42 billes.",
  "1) Des enfants. 2) Le nombre total. 3) 15 et 12. 4) Une addition. 5) 15 + 12 = 27 enfants.",
  "DÉFI. Vérifier que l'énoncé contient bien deux quantités et une question de total."])

f("CE1","Chercher le reste",
 ["Pour trouver ce qui reste, on enlève.", "Le plus grand nombre est au début.", "Vérifie : le reste doit être plus petit que le départ."],
 [E("Résous en suivant les 5 étapes.", "Un marchand a 85 mangues. Il en vend 40. Combien lui en reste-t-il ?", ETAPES),
  E("Résous en suivant les 5 étapes.", "Un livre a 60 pages. Amine en a lu 25. Combien lui reste-t-il de pages ?", ETAPES)],
 "Invente un problème où l'on doit enlever 18 à 50.",
 ["1) Des mangues. 2) Ce qui reste. 3) 85 et 40. 4) Une soustraction. 5) 85 − 40 = 45 mangues.",
  "1) Des pages. 2) Les pages restantes. 3) 60 et 25. 4) Une soustraction. 5) 60 − 25 = 35 pages.",
  "DÉFI. Vérifier la cohérence."])

f("CE1","« De plus que »",
 ["« De plus que » ne veut pas toujours dire qu'on ajoute.", "Si on cherche le plus grand : on ajoute. Si on cherche le plus petit : on enlève.", "Dessine deux barres pour comparer."],
 [E("Résous.", "Léa a 12 billes. Tom en a 5 de plus que Léa. Combien Tom a-t-il de billes ?", ETAPES),
  E("Résous.", "Tom a 17 billes. Il en a 5 de plus que Léa. Combien Léa a-t-elle de billes ?", ETAPES)],
 "Explique la différence entre les deux problèmes ci-dessus.",
 ["1) Deux enfants et des billes. 2) Le nombre de Tom. 3) 12 et 5. 4) Une addition (Tom a plus). 5) 12 + 5 = 17 billes.",
  "1) Deux enfants et des billes. 2) Le nombre de Léa, qui a moins. 3) 17 et 5. 4) Une soustraction. 5) 17 − 5 = 12 billes.",
  "DÉFI. Même énoncé, deux calculs différents : tout dépend de ce qu'on cherche."])

f("CE1","Données inutiles",
 ["Certains nombres ne servent pas.", "Avant de calculer, barre les nombres inutiles.", "Pose-toi la question : « de quoi ai-je besoin ? »"],
 [E("Résous en barrant les données inutiles.", "Paul a 8 ans, 2 chats et 35 €. Il achète un jeu à 20 €. Combien lui reste-t-il ?", ETAPES),
  E("Résous en barrant les données inutiles.", "Une classe a 24 élèves, 3 plants de tomates et 12 fenêtres. 8 élèves sont absents. Combien sont présents ?", ETAPES)],
 "Invente un problème avec un nombre inutile.",
 ["1) Un achat. 2) Ce qui reste. 3) 35 et 20 (8 ans et 2 chats sont inutiles). 4) Soustraction. 5) 35 − 20 = 15 €.",
  "1) Des élèves. 2) Les présents. 3) 24 et 8 (3 plants et 12 fenêtres inutiles). 4) Soustraction. 5) 24 − 8 = 16 élèves.",
  "DÉFI. Vérifier que le nombre ajouté ne sert à rien."])

f("CE1","Trouver la question",
 ["Parfois, on donne l'énoncé mais pas la question.", "Il faut écrire ce qu'on peut chercher.", "Puis on résout."],
 [E("Écris une question possible, puis résous.", "Dans un panier, il y a 32 fruits : 14 mangues et des bananes.", ETAPES),
  E("Écris une question possible, puis résous.", "Un bus part avec 45 passagers. 18 descendent à Mamoudzou.", ETAPES)],
 "Invente un énoncé sans question et fais-le terminer par un camarade.",
 ["1) Des fruits. 2) Le nombre de bananes. 3) 32 et 14. 4) Soustraction. 5) 32 − 14 = 18 bananes.",
  "1) Un bus. 2) Le nombre de passagers restants. 3) 45 et 18. 4) Soustraction. 5) 45 − 18 = 27 passagers.",
  "DÉFI. Vérifier que la question correspond aux données."])

# ═══════════ CE2 ═══════════
f("CE2","Deux étapes",
 ["Un problème à deux étapes demande deux calculs.", "On fait d'abord le premier calcul, puis on utilise le résultat.", "Écris les deux opérations l'une sous l'autre."],
 [E("Résous en deux étapes.", "Une école achète 25 livres à 8 € chacun, puis paie 40 € de livraison. Combien dépense-t-elle ?", ETAPES),
  E("Résous en deux étapes.", "Un fermier a 120 œufs. Il en casse 15 et vend le reste par boîtes de 6. Combien de boîtes ?", ETAPES)],
 "Invente un problème à deux étapes avec une multiplication puis une addition.",
 ["1) Un achat. 2) La dépense totale. 3) 25, 8 et 40. 4) × puis +. 5) 25 × 8 = 200 ; 200 + 40 = 240 €.",
  "1) Des œufs. 2) Le nombre de boîtes. 3) 120, 15 et 6. 4) − puis ÷. 5) 120 − 15 = 105 ; 105 ÷ 6 = 17 boîtes (reste 3).",
  "DÉFI. Vérifier les deux opérations enchaînées."])

f("CE2","Problèmes multiplicatifs",
 ["« Fois » indique une multiplication.", "On multiplie quand on répète une même quantité.", "Attention : « 3 fois plus » ne se calcule pas de la même façon que « 3 de plus »."],
 [E("Résous.", "Un carton contient 24 bouteilles. Combien de bouteilles dans 7 cartons ?", ETAPES),
  E("Résous.", "Une classe a 28 élèves. Chaque élève a 5 cahiers. Combien de cahiers en tout ?", ETAPES)],
 "Écris un problème où il faut faire 45 × 6.",
 ["1) Des cartons. 2) Le total de bouteilles. 3) 24 et 7. 4) Une multiplication. 5) 24 × 7 = 168 bouteilles.",
  "1) Des cahiers. 2) Le total. 3) 28 et 5. 4) Une multiplication. 5) 28 × 5 = 140 cahiers.",
  "DÉFI. Vérifier la répétition de la même quantité."])

f("CE2","Problèmes de partage",
 ["Partager, c'est diviser en parts égales.", "On cherche « combien de fois » ou « combien par personne ».", "Le reste doit être plus petit que le diviseur."],
 [E("Résous.", "72 bonbons sont partagés entre 8 enfants. Combien chacun ?", ETAPES),
  E("Résous.", "85 élèves partent en 4 bus. Combien par bus, et combien reste-t-il ?", ETAPES)],
 "Invente un partage dont le reste est 2.",
 ["1) Des bonbons. 2) La part de chacun. 3) 72 et 8. 4) Une division. 5) 72 ÷ 8 = 9 bonbons.",
  "1) Des élèves. 2) Le nombre par bus et le reste. 3) 85 et 4. 4) Division euclidienne. 5) 85 ÷ 4 = 21 reste 1.",
  "DÉFI. Exemple : 50 ÷ 6 = 8 reste 2."])

f("CE2","« De moins que »",
 ["« De moins que » : attention au sens.", "On compare deux quantités.", "Dessine deux barres, la plus petite représente le « moins »."],
 [E("Résous.", "Ali a 45 images. Il en a 18 de moins que Samir. Combien Samir en a-t-il ?", ETAPES),
  E("Résous.", "Samir a 63 images. Ali en a 18 de moins. Combien Ali en a-t-il ?", ETAPES)],
 "Explique pourquoi les deux problèmes ne donnent pas le même résultat.",
 ["1) Des images. 2) Le nombre de Samir, qui a plus. 3) 45 et 18. 4) Addition. 5) 45 + 18 = 63 images.",
  "1) Des images. 2) Le nombre d'Ali, qui a moins. 3) 63 et 18. 4) Soustraction. 5) 63 − 18 = 45 images.",
  "DÉFI. Dans le premier, on cherche le plus grand ; dans le second, le plus petit."])

f("CE2","Problème à l'envers",
 ["On connaît la fin, il faut retrouver le début.", "On fait l'opération inverse.", "On vérifie en refaisant le chemin normal."],
 [E("Résous.", "J'ai fini avec 17 billes. J'en ai perdu 8. Combien en avais-je au départ ?", ETAPES),
  E("Résous.", "Après avoir dépensé 25 €, il me reste 40 €. Combien avais-je ?", ETAPES)],
 "Invente un problème à l'envers dont la réponse est 60.",
 ["1) Des billes. 2) Le nombre de départ. 3) 17 et 8. 4) Addition (opération inverse). 5) 17 + 8 = 25 billes.",
  "1) De l'argent. 2) La somme de départ. 3) 25 et 40. 4) Addition. 5) 25 + 40 = 65 €.",
  "DÉFI. Exemple : « J'ai donné 15, il me reste 45. Combien avais-je ? » → 60."])

# ═══════════ CM1 ═══════════
f("CM1","Multiplication puis addition",
 ["Repère les deux étapes avant de calculer.", "La première opération sert à la seconde.", "Écris chaque étape sur une ligne."],
 [E("Résous en deux étapes.", "Un club achète 18 maillots à 25 € et 3 ballons à 12 €. Combien dépense-t-il ?", ETAPES),
  E("Résous en deux étapes.", "Une école commande 6 cartons de 24 cahiers, puis en distribue 100. Combien en reste-t-il ?", ETAPES)],
 "Invente un problème qui se résout par 15 × 4 + 30.",
 ["1) Un achat. 2) La dépense. 3) 18, 25, 3, 12. 4) × puis +. 5) 18 × 25 = 450 ; 3 × 12 = 36 ; 450 + 36 = 486 €.",
  "1) Des cahiers. 2) Ce qui reste. 3) 6, 24, 100. 4) × puis −. 5) 6 × 24 = 144 ; 144 − 100 = 44 cahiers.",
  "DÉFI. Vérifier l'ordre des opérations."])

f("CM1","Proportionnalité",
 ["Deux grandeurs sont proportionnelles si doubler l'une double l'autre.", "On cherche d'abord la valeur d'une unité.", "Puis on multiplie."],
 [E("Résous.", "3 kg de riz coûtent 12 €. Combien coûtent 7 kg ?", ETAPES),
  E("Résous.", "5 cahiers coûtent 15 €. Combien coûtent 12 cahiers ?", ETAPES)],
 "Un cycliste parcourt 45 km en 3 h. Combien en 5 h ?",
 ["1) Du riz. 2) Le prix de 7 kg. 3) 3 kg → 12 €. 4) ÷ puis ×. 5) 12 ÷ 3 = 4 €/kg ; 7 × 4 = 28 €.",
  "1) Des cahiers. 2) Le prix de 12. 3) 5 → 15 €. 4) ÷ puis ×. 5) 15 ÷ 5 = 3 € ; 12 × 3 = 36 €.",
  "DÉFI. 45 ÷ 3 = 15 km/h ; 15 × 5 = 75 km."])

f("CM1","Comparer deux quantités",
 ["Pour comparer, on calcule la différence.", "On soustrait la plus petite de la plus grande.", "La réponse s'exprime en « de plus » ou « de moins »."],
 [E("Résous.", "Un cinéma a vendu 245 places le samedi et 187 le dimanche. Combien de places de plus le samedi ?", ETAPES),
  E("Résous.", "Deux villages ont 1 240 et 985 habitants. Quelle est la différence ?", ETAPES)],
 "Invente un problème de comparaison avec une différence de 45.",
 ["1) Des places. 2) La différence. 3) 245 et 187. 4) Soustraction. 5) 245 − 187 = 58 places de plus.",
  "1) Des habitants. 2) La différence. 3) 1 240 et 985. 4) Soustraction. 5) 1 240 − 985 = 255 habitants.",
  "DÉFI. Vérifier la formulation « de plus »."])

f("CM1","Données manquantes ou inutiles",
 ["Toutes les données ne servent pas.", "Parfois, il manque une information : il faut le dire.", "On ne peut pas toujours calculer."],
 [E("Résous ou explique ce qui manque.", "Un train part à 8 h avec 320 passagers. 145 descendent. Combien reste-t-il de passagers ?", ETAPES),
  E("Résous ou explique ce qui manque.", "Un jardin mesure 25 m de long. Combien de clôture faut-il acheter pour l'entourer ?", ETAPES)],
 "Invente un problème où il manque une donnée.",
 ["1) Des passagers. 2) Ce qui reste. 3) 320 et 145 (8 h inutile). 4) Soustraction. 5) 320 − 145 = 175 passagers.",
  "1) Un jardin. 2) Le périmètre. 3) Il manque la largeur ! 4) Impossible sans elle. 5) On ne peut pas calculer.",
  "DÉFI. Vérifier que l'élève identifie la donnée manquante."])

f("CM1","Problème à l'envers",
 ["La fin est connue, le début ne l'est pas.", "On inverse les opérations dans l'ordre inverse.", "On vérifie en refaisant le chemin."],
 [E("Résous.", "Je pense à un nombre, je le multiplie par 4 puis j'ajoute 7. J'obtiens 39. Quel est ce nombre ?", ETAPES),
  E("Résous.", "Après avoir donné 12 billes et reçu 5, j'ai 30 billes. Combien en avais-je ?", ETAPES)],
 "Invente un problème à l'envers avec deux opérations.",
 ["1) Un nombre. 2) Le nombre de départ. 3) ×4, +7, résultat 39. 4) On inverse. 5) 39 − 7 = 32 ; 32 ÷ 4 = 8.",
  "1) Des billes. 2) Le nombre de départ. 3) −12, +5, 30. 4) On inverse. 5) 30 − 5 = 25 ; 25 + 12 = 37 billes.",
  "DÉFI. Vérifier la double inversion."])

# ═══════════ CM2 ═══════════
f("CM2","Problèmes à plusieurs étapes",
 ["Découpe le problème en étapes numérotées.", "Chaque étape a une seule opération.", "Vérifie la vraisemblance du résultat."],
 [E("Résous en étapes.", "Un commerçant achète 45 cartons de 12 bouteilles à 2 € l'unité. Il revend chaque bouteille 3,50 €. Quel est son bénéfice ?", ETAPES),
  E("Résous en étapes.", "Une école a 8 classes de 27 élèves. 43 élèves partent en sortie. Combien restent ?", ETAPES)],
 "Invente un problème à trois étapes et résous-le.",
 ["1) Un commerce. 2) Le bénéfice. 3) 45, 12, 2, 3,50. 4) ×, ×, −. 5) 45 × 12 = 540 bouteilles ; 540 × 2 = 1 080 € ; 540 × 3,50 = 1 890 € ; bénéfice 810 €.",
  "1) Des élèves. 2) Ceux qui restent. 3) 8, 27, 43. 4) × puis −. 5) 8 × 27 = 216 ; 216 − 43 = 173 élèves.",
  "DÉFI. Vérifier l'enchaînement."])

f("CM2","Pourcentages",
 ["Un pourcentage est une fraction sur 100.", "20 % de 80 = 80 × 20 ÷ 100.", "Pour une remise : on enlève le montant trouvé."],
 [E("Résous.", "Un vélo coûte 240 €. Il est soldé à −25 %. Quel est le nouveau prix ?", ETAPES),
  E("Résous.", "Une classe de 30 élèves compte 60 % de filles. Combien de filles ?", ETAPES)],
 "Un article passe de 80 € à 60 €. Quel est le pourcentage de remise ?",
 ["1) Un achat. 2) Le prix soldé. 3) 240 et 25 %. 4) Pourcentage puis soustraction. 5) 25 % de 240 = 60 ; 240 − 60 = 180 €.",
  "1) Des élèves. 2) Le nombre de filles. 3) 30 et 60 %. 4) Pourcentage. 5) 60 % de 30 = 18 filles.",
  "DÉFI. Remise de 20 € sur 80 € = 25 %."])

f("CM2","Vitesse, distance, durée",
 ["distance = vitesse × temps.", "temps = distance ÷ vitesse. vitesse = distance ÷ temps.", "Attention aux unités : minutes ou heures."],
 [E("Résous.", "Un car roule à 80 km/h pendant 3 h 30. Quelle distance parcourt-il ?", ETAPES),
  E("Résous.", "Un cycliste parcourt 45 km à 15 km/h. Combien de temps met-il ?", ETAPES)],
 "Un piéton marche 6 km en 1 h 30. Quelle est sa vitesse en km/h ?",
 ["1) Un trajet. 2) La distance. 3) 80 km/h et 3,5 h. 4) Multiplication. 5) 80 × 3,5 = 280 km.",
  "1) Un trajet. 2) La durée. 3) 45 km et 15 km/h. 4) Division. 5) 45 ÷ 15 = 3 h.",
  "DÉFI. 6 km en 1,5 h → 6 ÷ 1,5 = 4 km/h."])

f("CM2","Fractions et partages",
 ["Une fraction partage une unité.", "3/4 de 80 = 80 ÷ 4 × 3.", "On calcule d'abord la part d'une unité."],
 [E("Résous.", "Un héritage de 12 000 € est partagé : 1/3 au fils aîné, le reste aux deux autres. Combien reçoit l'aîné ?", ETAPES),
  E("Résous.", "Un réservoir contient 60 L. On en utilise les 2/5. Combien reste-t-il ?", ETAPES)],
 "Un gâteau est coupé en 8 parts. Tu en manges 3. Quelle fraction reste-t-il ?",
 ["1) Un héritage. 2) La part de l'aîné. 3) 12 000 et 1/3. 4) Fraction. 5) 12 000 ÷ 3 = 4 000 €.",
  "1) Un réservoir. 2) Ce qui reste. 3) 60 L et 2/5. 4) Fraction puis soustraction. 5) 2/5 de 60 = 24 ; 60 − 24 = 36 L.",
  "DÉFI. 5/8 restent."])

f("CM2","Problèmes ouverts",
 ["Un problème ouvert a plusieurs solutions possibles.", "Il faut chercher, essayer, vérifier.", "On explique sa démarche : il n'y a pas qu'une seule bonne réponse."],
 [E("Cherche au moins deux solutions.", "Avec 100 €, achète des livres à 12 € et des cahiers à 5 €. Dépense exactement 100 €.", ETAPES),
  E("Cherche au moins deux solutions.", "Un rectangle a un périmètre de 24 cm. Quelles peuvent être ses dimensions ?", ETAPES)],
 "Trouve trois façons de payer 50 € avec des billets de 5, 10 et 20.",
 ["1) Plusieurs réponses. 2) Vérifier que le total fait 100 €. Ex. : 5 livres (60 €) + 8 cahiers (40 €) = 100 €.",
  "1) Un rectangle. 2) P = (L + l) × 2 = 24 donc L + l = 12. 3) Solutions : 1×11, 2×10, 3×9, 4×8, 5×7.",
  "DÉFI. Ex. : 5 billets de 10 ; 2 de 20 + 1 de 10 ; 1 de 20 + 3 de 10."])
