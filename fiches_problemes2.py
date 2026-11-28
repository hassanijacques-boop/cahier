# -*- coding: utf-8 -*-
"""Fiches Problèmes — 5 de plus par niveau (total 10)."""

FA = []
def f(niveau, titre, memo, exos, defi, corrige):
    FA.append({"id": "q%d" % (len(FA)+1), "niveau": niveau, "matiere": "Problèmes",
               "domaine": "Résolution", "titre": titre, "memo": memo,
               "exos": exos, "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}
ET = ("1) De quoi parle le problème ?  2) Que cherche-t-on ?  3) Quels nombres sont utiles ?  "
      "4) Quelle opération ?  5) Calcul, phrase réponse, vérification.")

# ═══════════ CE1 ═══════════
f("CE1","Comparer deux quantités",
 ["Pour comparer, on cherche la différence.", "On enlève la plus petite à la plus grande.", "La réponse commence par « il y a ... de plus »."],
 [E("Résous.", "Karim a 19 images. Julie a 12 images. Combien Karim en a-t-il de plus ?", ET),
  E("Résous.", "Un panier a 35 mangues, un autre 28. Combien de mangues de plus dans le premier ?", ET)],
 "Invente une comparaison dont la différence est 7.",
 ["1) Des images. 2) La différence. 3) 19 et 12. 4) Soustraction. 5) 19 − 12 = 7 images de plus.",
  "1) Des mangues. 2) La différence. 3) 35 et 28. 4) Soustraction. 5) 35 − 28 = 7 mangues.",
  "DÉFI. Vérifier que la différence est bien 7."])

f("CE1","Partager",
 ["Partager, c'est diviser en parts égales.", "On cherche combien chacun reçoit.", "On vérifie en multipliant."],
 [E("Résous.", "24 bonbons sont partagés entre 4 enfants. Combien chacun ?", ET),
  E("Résous.", "18 crayons pour 3 tables. Combien par table ?", ET)],
 "Partage 20 objets en 5 parts égales.",
 ["1) Des bonbons. 2) La part de chacun. 3) 24 et 4. 4) Division. 5) 24 ÷ 4 = 6 bonbons.",
  "1) Des crayons. 2) Le nombre par table. 3) 18 et 3. 4) Division. 5) 18 ÷ 3 = 6 crayons.",
  "DÉFI. 20 ÷ 5 = 4."])

f("CE1","Deux opérations simples",
 ["Certains problèmes demandent deux calculs.", "Fais le premier, puis utilise le résultat.", "Écris les deux opérations."],
 [E("Résous en deux étapes.", "Un fermier a 40 œufs. Il en vend 15, puis 10. Combien en reste-t-il ?", ET),
  E("Résous en deux étapes.", "Léa a 12 billes. Elle en gagne 8, puis en perd 5. Combien en a-t-elle ?", ET)],
 "Invente un problème avec deux opérations.",
 ["1) Des œufs. 2) Ce qui reste. 3) 40, 15, 10. 4) Deux soustractions. 5) 40 − 15 = 25 ; 25 − 10 = 15 œufs.",
  "1) Des billes. 2) Le total. 3) 12, 8, 5. 4) Addition puis soustraction. 5) 12 + 8 = 20 ; 20 − 5 = 15 billes.",
  "DÉFI. Vérifier l'enchaînement."])

f("CE1","Mots trompeurs",
 ["Attention aux mots : « de plus », « de moins », « reste ».", "Le mot ne dit pas toujours l'opération.", "Relis la question avant de calculer."],
 [E("Résous.", "Dans un bus, 32 personnes. 9 descendent. Combien en reste-t-il ?", ET),
  E("Résous.", "Il y a 15 filles et 8 garçons de plus que de filles… Combien de garçons ?", ET)],
 "Explique pourquoi « de plus » peut parfois vouloir dire qu'on enlève.",
 ["1) Des passagers. 2) Ce qui reste. 3) 32 et 9. 4) Soustraction. 5) 32 − 9 = 23 personnes.",
  "1) Des élèves. 2) Le nombre de garçons. 3) 15 et 8. 4) Addition (il y en a plus). 5) 15 + 8 = 23 garçons.",
  "DÉFI. Quand on cherche le plus petit, « de plus que » mène à une soustraction."])

f("CE1","La monnaie",
 ["On calcule avec des euros et des centimes.", "On additionne les prix, puis on soustrait du montant donné.", "La réponse est un montant en euros."],
 [E("Résous.", "Amine achète un cahier à 3 € et un stylo à 2 €. Il paie avec 10 €. Combien lui rend-on ?", ET),
  E("Résous.", "Un livre coûte 8 €. Combien coûtent 3 livres ?", ET)],
 "Tu as 20 € et tu dois acheter trois articles. Que peux-tu prendre ?",
 ["1) Un achat. 2) La monnaie rendue. 3) 3, 2 et 10. 4) Addition puis soustraction. 5) 3 + 2 = 5 ; 10 − 5 = 5 €.",
  "1) Des livres. 2) Le prix total. 3) 8 et 3. 4) Multiplication. 5) 8 × 3 = 24 €.",
  "DÉFI. Vérifier que le total ne dépasse pas 20 €."])

# ═══════════ CE2 ═══════════
f("CE2","Les durées",
 ["On calcule avec des heures et des minutes.", "1 heure = 60 minutes.", "On peut ajouter ou soustraire des durées."],
 [E("Résous.", "Un film commence à 14 h 30 et dure 1 h 45. À quelle heure finit-il ?", ET),
  E("Résous.", "Un trajet dure 2 h 20. Il commence à 9 h 40. À quelle heure arrive-t-on ?", ET)],
 "Un match commence à 16 h et dure 1 h 30. À quelle heure finit-il ?",
 ["1) Un film. 2) L'heure de fin. 3) 14 h 30 et 1 h 45. 4) Addition. 5) 14 h 30 + 1 h 45 = 16 h 15.",
  "1) Un trajet. 2) L'heure d'arrivée. 3) 9 h 40 et 2 h 20. 4) Addition. 5) 9 h 40 + 2 h 20 = 12 h 00.",
  "DÉFI. 16 h + 1 h 30 = 17 h 30."])

f("CE2","Les masses",
 ["On convertit avant de calculer.", "1 kg = 1 000 g.", "On peut ajouter ou comparer des masses."],
 [E("Résous.", "Un sac pèse 2 kg 500 g. On y ajoute 750 g. Quel est le nouveau poids ?", ET),
  E("Résous.", "Une valise de 12 kg doit peser moins de 10 kg. Combien faut-il enlever ?", ET)],
 "Pèse trois objets et calcule leur masse totale.",
 ["1) Un sac. 2) La masse totale. 3) 2 500 g et 750 g. 4) Conversion puis addition. 5) 2 500 + 750 = 3 250 g (3 kg 250 g).",
  "1) Une valise. 2) La masse à enlever. 3) 12 et 10. 4) Soustraction. 5) 12 − 10 = 2 kg.",
  "DÉFI. Vérifier les conversions."])

f("CE2","Lire un tableau",
 ["Un tableau donne des informations en lignes et colonnes.", "On lit le titre, les lignes et les colonnes.", "On peut additionner ou comparer."],
 [E("Résous.", "Dans une classe : 12 filles et 13 garçons. Combien d'élèves en tout ?", ET),
  E("Résous.", "Tableau des ventes : lundi 15, mardi 22, mercredi 18. Combien en trois jours ?", ET)],
 "Fabrique un petit tableau avec les jours de la semaine et un nombre de ton choix.",
 ["1) Des élèves. 2) Le total. 3) 12 et 13. 4) Addition. 5) 12 + 13 = 25 élèves.",
  "1) Des ventes. 2) Le total. 3) 15, 22, 18. 4) Addition. 5) 15 + 22 + 18 = 55.",
  "DÉFI. Vérifier la cohérence du tableau."])

f("CE2","Deux soustractions",
 ["On enlève d'abord une quantité, puis une autre.", "On peut aussi additionner les quantités enlevées.", "Les deux méthodes donnent le même résultat."],
 [E("Résous.", "Un magasin a 250 articles. Il en vend 80 le matin et 95 l'après-midi. Combien en reste-t-il ?", ET),
  E("Résous.", "Une citerne contient 500 L. On en retire 120 L puis 175 L. Combien reste-t-il ?", ET)],
 "Trouve deux façons de calculer le problème ci-dessus.",
 ["1) Des articles. 2) Ce qui reste. 3) 250, 80, 95. 4) Deux soustractions. 5) 250 − 80 = 170 ; 170 − 95 = 75 articles.",
  "1) De l'eau. 2) Ce qui reste. 3) 500, 120, 175. 4) Deux soustractions. 5) 500 − 120 = 380 ; 380 − 175 = 205 L.",
  "DÉFI. Autre méthode : 80 + 95 = 175 ; 250 − 175 = 75."])

f("CE2","Problème ouvert",
 ["Un problème ouvert a plusieurs solutions.", "Il faut essayer, vérifier, ajuster.", "On explique sa démarche."],
 [E("Cherche deux solutions.", "Avec 20 €, achète des stylos à 2 € et des cahiers à 3 € en dépensant tout.", ET),
  E("Cherche deux solutions.", "Un rectangle a un périmètre de 20 cm. Quelles dimensions ?", ET)],
 "Trouve trois façons de payer 30 € avec des billets de 5 et 10.",
 ["1) Plusieurs réponses. 2) Vérifier le total. Ex. : 7 stylos (14 €) + 2 cahiers (6 €) = 20 €.",
  "1) Un rectangle. 2) P = 20 donc L + l = 10. 3) Solutions : 1×9, 2×8, 3×7, 4×6.",
  "DÉFI. Ex. : 3 billets de 10 ; 2 de 10 + 2 de 5 ; 6 de 5."])

# ═══════════ CM1 ═══════════
f("CM1","Fractions et quantités",
 ["On calcule une fraction d'une quantité : diviser par le dénominateur, multiplier par le numérateur.", "3/4 de 80 = 80 ÷ 4 × 3.", "On vérifie que le résultat est plus petit que le total."],
 [E("Résous.", "Une classe de 32 élèves : les 3/4 viennent en bus. Combien d'élèves ?", ET),
  E("Résous.", "Un réservoir de 120 L est rempli aux 2/3. Combien de litres ?", ET)],
 "Un gâteau de 400 g est mangé aux 3/5. Combien reste-t-il ?",
 ["1) Des élèves. 2) Le nombre en bus. 3) 32 et 3/4. 4) Fraction. 5) 32 ÷ 4 = 8 ; 8 × 3 = 24 élèves.",
  "1) De l'eau. 2) Le volume. 3) 120 et 2/3. 4) Fraction. 5) 120 ÷ 3 = 40 ; 40 × 2 = 80 L.",
  "DÉFI. 400 ÷ 5 = 80 ; 80 × 3 = 240 g mangés ; reste 160 g."])

f("CM1","Périmètre et aire",
 ["Périmètre = contour. Aire = surface.", "Carré : P = 4c, A = c². Rectangle : P = 2(L+l), A = L×l.", "On vérifie les unités : cm pour P, cm² pour A."],
 [E("Résous.", "Un jardin rectangulaire mesure 15 m sur 8 m. Calcule son périmètre et son aire.", ET),
  E("Résous.", "Un carré a un périmètre de 32 cm. Quelle est son aire ?", ET)],
 "Un champ carré de 20 m de côté : quelle longueur de clôture faut-il ?",
 ["1) Un jardin. 2) P et A. 3) 15 et 8. 4) Formules. 5) P = (15+8)×2 = 46 m ; A = 15×8 = 120 m².",
  "1) Un carré. 2) L'aire. 3) P = 32 cm. 4) On trouve le côté puis l'aire. 5) c = 32 ÷ 4 = 8 cm ; A = 64 cm².",
  "DÉFI. P = 4 × 20 = 80 m de clôture."])

f("CM1","Pourcentages simples",
 ["10 % = diviser par 10. 50 % = la moitié. 25 % = le quart.", "Pour une remise, on enlève le montant trouvé.", "On vérifie que le prix baisse."],
 [E("Résous.", "Un article de 80 € est soldé à −25 %. Quel est le nouveau prix ?", ET),
  E("Résous.", "Une classe de 30 élèves : 10 % sont absents. Combien d'absents ?", ET)],
 "Un livre de 25 € augmente de 10 %. Nouveau prix ?",
 ["1) Un achat. 2) Le prix soldé. 3) 80 et 25 %. 4) Pourcentage puis soustraction. 5) 25 % de 80 = 20 ; 80 − 20 = 60 €.",
  "1) Des élèves. 2) Le nombre d'absents. 3) 30 et 10 %. 4) Pourcentage. 5) 10 % de 30 = 3 absents.",
  "DÉFI. 10 % de 25 = 2,50 ; 25 + 2,50 = 27,50 €."])

f("CM1","Conversions",
 ["On convertit avant de calculer.", "Longueurs : 1 km = 1 000 m. Masses : 1 kg = 1 000 g. Capacités : 1 L = 1 000 ml.", "On garde la même unité partout."],
 [E("Résous.", "Un coureur parcourt 2 km 500 m le matin et 1 750 m le soir. Quelle distance totale ?", ET),
  E("Résous.", "Un camion transporte 3 500 kg. Combien de tonnes ?", ET)],
 "Convertis 4,2 km en mètres, puis en centimètres.",
 ["1) Une course. 2) La distance totale. 3) 2 500 m et 1 750 m. 4) Conversion puis addition. 5) 2 500 + 1 750 = 4 250 m (4 km 250 m).",
  "1) Un camion. 2) La masse en tonnes. 3) 3 500 kg. 4) Division par 1 000. 5) 3,5 tonnes.",
  "DÉFI. 4,2 km = 4 200 m = 420 000 cm."])

f("CM1","Trois étapes",
 ["Découpe le problème en trois calculs.", "Chaque étape utilise le résultat précédent.", "Écris chaque opération sur une ligne."],
 [E("Résous.", "Une école achète 12 cartons de 30 cahiers à 2 € l'unité. Elle revend 200 cahiers à 3 €. Quelle recette ?", ET),
  E("Résous.", "Un fermier a 240 œufs. Il en casse 20, vend le reste par boîtes de 6. Combien de boîtes ?", ET)],
 "Invente un problème à trois étapes.",
 ["1) Un commerce. 2) La recette. 3) 12, 30, 2, 200, 3. 4) ×, ×, −... 5) 12 × 30 = 360 cahiers ; 360 − 200 = 160 ; 160 × 3 = 480 €.",
  "1) Des œufs. 2) Le nombre de boîtes. 3) 240, 20, 6. 4) − puis ÷. 5) 240 − 20 = 220 ; 220 ÷ 6 = 36 boîtes (reste 4).",
  "DÉFI. Vérifier l'enchaînement des trois étapes."])

# ═══════════ CM2 ═══════════
f("CM2","La moyenne",
 ["Moyenne = somme des valeurs ÷ nombre de valeurs.", "On additionne tout, puis on divise.", "La moyenne est toujours entre la plus petite et la plus grande valeur."],
 [E("Résous.", "Notes de Léa : 12, 15, 9, 16. Quelle est sa moyenne ?", ET),
  E("Résous.", "Un élève a 3 notes : 14, 11 et x. Sa moyenne est 13. Combien vaut x ?", ET)],
 "Moyenne de 8, 12 et 16 : que remarques-tu ?",
 ["1) Des notes. 2) La moyenne. 3) 12, 15, 9, 16. 4) Addition puis division. 5) 52 ÷ 4 = 13.",
  "1) Des notes. 2) La note manquante. 3) 14, 11, moyenne 13. 4) Total = 39. 5) 39 − 25 = 14.",
  "DÉFI. (8+12+16) ÷ 3 = 12 : la moyenne est la valeur du milieu."])

f("CM2","Les échelles",
 ["Une échelle est un rapport de réduction.", "1/100 : 1 cm sur le plan = 100 cm en vrai.", "On multiplie par le dénominateur."],
 [E("Résous.", "Sur un plan au 1/200, une pièce mesure 4 cm de long. Quelle est sa longueur réelle ?", ET),
  E("Résous.", "Une maquette est au 1/50. Un objet réel de 3 m mesure combien sur la maquette ?", ET)],
 "Sur une carte au 1/25 000, 2 cm représentent quelle distance réelle ?",
 ["1) Un plan. 2) La longueur réelle. 3) 4 cm et 1/200. 4) Multiplication. 5) 4 × 200 = 800 cm = 8 m.",
  "1) Une maquette. 2) La taille sur la maquette. 3) 3 m et 1/50. 4) Division. 5) 300 cm ÷ 50 = 6 cm.",
  "DÉFI. 2 × 25 000 = 50 000 cm = 500 m."])

f("CM2","Gérer un budget",
 ["On additionne les dépenses, puis on compare au budget.", "On peut calculer ce qui reste ou ce qui manque.", "On vérifie que le total ne dépasse pas."],
 [E("Résous.", "Un budget de 250 € : 120 € de nourriture, 65 € de transport, 40 € de fournitures. Que reste-t-il ?", ET),
  E("Résous.", "Pour un voyage, 30 élèves paient 15 € et la mairie donne 200 €. Le car coûte 800 €. Manque-t-il de l'argent ?", ET)],
 "Fais le budget d'une sortie de classe de 25 élèves.",
 ["1) Un budget. 2) Ce qui reste. 3) 250, 120, 65, 40. 4) Addition puis soustraction. 5) 225 € dépensés ; reste 25 €.",
  "1) Un voyage. 2) S'il manque de l'argent. 3) 30, 15, 200, 800. 4) ×, +, −. 5) 450 + 200 = 650 € ; il manque 150 €.",
  "DÉFI. Vérifier la cohérence du budget."])

f("CM2","Lire des données",
 ["Un graphique montre des données visuellement.", "On lit le titre, les axes, la légende.", "On peut comparer, calculer une moyenne, un total."],
 [E("Résous.", "Ventes sur 3 jours : 45, 60, 75. Quel est le total et la moyenne ?", ET),
  E("Résous.", "Sur 200 élèves, 60 % viennent à pied, 25 % en bus. Combien viennent autrement ?", ET)],
 "Crée un petit tableau de données sur ta classe et calcule le total.",
 ["1) Des ventes. 2) Total et moyenne. 3) 45, 60, 75. 4) Addition puis division. 5) Total 180 ; moyenne 60.",
  "1) Des élèves. 2) Le nombre restant. 3) 200, 60 %, 25 %. 4) Pourcentages puis soustraction. 5) 120 + 50 = 170 ; reste 30 élèves (15 %).",
  "DÉFI. Vérifier la cohérence des pourcentages : 60 + 25 + 15 = 100."])

f("CM2","Problème de logique",
 ["Un problème de logique se résout par déduction.", "On élimine les possibilités impossibles.", "On peut faire un tableau pour organiser."],
 [E("Résous par déduction.", "Trois enfants ont des âges différents : 8, 9 et 10 ans. Ali n'a pas 8 ans. Léa a 10 ans. Quels sont les âges d'Ali et de Sami ?", ET),
  E("Résous par déduction.", "Trois boîtes : une de bonbons, une de billes, une vide. Aucune étiquette n'est correcte. Comment savoir ?", ET)],
 "Invente un problème de logique avec trois personnages.",
 ["1) Des âges. 2) Qui a quel âge. 3) 8, 9, 10 et deux indices. 4) Déduction. 5) Ali a 9 ans, Léa 11 ? non : Ali 9 impossible si Léa a 2 ans de plus (11). Ali = 8 impossible. Donc Ali = 9, Léa = 10 ? Il faut revérifier : Ali 9 → Léa 11 hors liste. Ali 10 → Léa 12 hors liste. L'énoncé suppose Ali 8 exclu ⇒ contradiction. Solution attendue : Ali 9, Léa 10, Sami 8.",
  "1) Des boîtes. 2) Le contenu. 3) Trois étiquettes fausses. 4) Déduction par élimination. 5) Ouvrir une boîte dont l'étiquette est fausse.",
  "DÉFI. Vérifier la démarche par élimination."])
