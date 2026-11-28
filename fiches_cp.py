# -*- coding: utf-8 -*-
"""Fiches CP — français et mathématiques (très courtes)."""

F4 = []
def f(matiere, domaine, titre, memo, exos, defi, corrige):
    F4.append({"id": "cp-%d" % (len(F4)+1), "niveau": "CP", "matiere": matiere,
               "domaine": domaine, "titre": titre, "memo": memo,
               "exos": exos, "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}

f("Français","Les sons","Entendre le son [a]",
 ["Le son [a] s'écrit avec la lettre a.",
  "On l'entend dans : papa, chat, avion, table.",
  "On peut le chanter longtemps : aaaaa."],
 [E("Entoure les mots où on entend [a].", "papa – lune – chat – table – vélo – ami"),
  E("Écris deux mots où on entend [a].", ""),
  E("Dans quel mot n'entend-on PAS [a] ?", "sac – mur – plat – rat"),
  E("Lis à voix haute puis recopie :", "papa, chat, ami")],
 "Cherche dans ta chambre trois objets dont le nom contient le son [a].",
 ["1. papa, chat, table, ami", "2. Exemples : sac, plat, avion.",
  "3. mur", "4. Recopie fidèle (vérifier l'écriture).",
  "DÉFI. Exemples : lampe, table, drap."])

f("Français","Lire","Lire des syllabes",
 ["Une syllabe est un morceau de mot : pa-pa, cha-ton.",
  "On frappe dans ses mains pour compter les syllabes.",
  "On lit en attachant les lettres : p + a = pa."],
 [E("Lis puis recopie chaque syllabe.", "pa – ma – ta – ra – sa"),
  E("Combien de syllabes ?", "a) papa → .......", "b) chocolat → .......", "c) chat → ......."),
  E("Assemble pour former un mot.", "cha + ton = .......   /   pa + pa = .......   /   ma + man = ......."),
  E("Sépare en syllabes.", "banane → .......   /   tomate → .......")],
 "Trouve trois mots de deux syllabes et écris-les sur ton cahier.",
 ["1. Recopie fidèle.", "2. a) 2 — b) 3 — c) 1", "3. chaton, papa, maman",
  "4. ba-na-ne / to-ma-te", "DÉFI. Exemples : vélo, tapis, livre."])

f("Français","Écrire","Écrire les lettres",
 ["On écrit de gauche à droite, en partant du haut.",
  "Les majuscules sont plus grandes que les minuscules.",
  "On tient son crayon entre le pouce et l'index."],
 [E("Recopie en minuscules.", "A – E – M – R – S"),
  E("Recopie en majuscules.", "a – e – m – r – s"),
  E("Écris ton prénom en majuscules puis en minuscules.", ""),
  E("Recopie la phrase en respectant la majuscule.", "le chat dort")],
 "Écris les cinq voyelles en majuscules et en minuscules.",
 ["1. a, e, m, r, s", "2. A, E, M, R, S", "3. Réponse personnelle.",
  "4. Le chat dort.", "DÉFI. A E I O U / a e i o u."])

f("Français","Vocabulaire","Les mots de la classe",
 ["La classe contient des objets qu'on nomme : table, chaise, tableau.",
  "Chaque objet a un nom précis.",
  "On peut décrire sa couleur et sa forme."],
 [E("Nomme cinq objets de ta classe.", ""),
  E("Associe l'objet et son usage.", "crayon – ciseaux – livre → couper / écrire / lire"),
  E("De quelle couleur est le tableau de ta classe ?", ""),
  E("Écris une phrase avec le mot « table ».", "")],
 "Décris trois objets de ton casier en une phrase chacun.",
 ["1. Table, chaise, tableau, crayon, cahier…",
  "2. crayon → écrire ; ciseaux → couper ; livre → lire",
  "3. Réponse personnelle (souvent noir ou vert).",
  "4. Exemple : « La table est grande. »", "DÉFI. Vérifier la précision des descriptions."])

f("Maths","Les nombres","Compter jusqu'à 10",
 ["On compte : 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.",
  "Chaque nombre correspond à une quantité.",
  "On peut compter sur ses doigts."],
 [E("Compte et écris le nombre.", "a) ✏️✏️✏️ → .......", "b) ⚽⚽⚽⚽⚽ → ......."),
  E("Écris les nombres de 1 à 10 dans l'ordre.", ""),
  E("Quel nombre vient après ?", "a) 4 → .......   b) 7 → .......   c) 9 → ......."),
  E("Quel nombre vient avant ?", "a) 3 → .......   b) 6 → .......   c) 10 → .......")],
 "Compte les objets de ta trousse et écris le nombre.",
 ["1. a) 3 — b) 5", "2. 1 2 3 4 5 6 7 8 9 10", "3. a) 5 — b) 8 — c) 10",
  "4. a) 2 — b) 5 — c) 9", "DÉFI. Vérifier le comptage un à un."])

f("Maths","Calcul","Ajouter et enlever",
 ["Ajouter, c'est mettre ensemble : 3 + 2 = 5.",
  "Enlever, c'est retirer : 5 − 2 = 3.",
  "On peut utiliser ses doigts ou des objets."],
 [E("Calcule.", "a) 2 + 3 = .......   b) 4 + 1 = .......   c) 6 + 2 = ......."),
  E("Calcule.", "a) 5 − 1 = .......   b) 7 − 3 = .......   c) 9 − 4 = ......."),
  E("Combien font 5 + 5 ?", ""),
  E("J'ai 4 billes, j'en perds 2. Combien m'en reste-t-il ?", "")],
 "Invente une addition et une soustraction dont le résultat est 6.",
 ["1. a) 5 — b) 5 — c) 8", "2. a) 4 — b) 4 — c) 5", "3. 10",
  "4. 4 − 2 = 2 billes.", "DÉFI. Exemples : 3 + 3 = 6 ; 8 − 2 = 6."])

f("Maths","Se repérer","Les formes",
 ["Les formes : carré, rectangle, triangle, cercle.",
  "Le carré a 4 côtés égaux. Le triangle a 3 côtés.",
  "Le cercle est rond."],
 [E("Nomme chaque forme.", "a) 3 côtés → .......", "b) 4 côtés égaux → .......", "c) tout rond → ......."),
  E("Combien de côtés a un rectangle ?", ""),
  E("Cherche dans ta classe un objet carré et un objet rond.", ""),
  E("Dessine un triangle sur ton cahier.", "")],
 "Trouve trois objets de ta maison qui ont la forme d'un cercle.",
 ["1. a) triangle — b) carré — c) cercle", "2. 4 côtés",
  "3. Exemples : une fenêtre (carré), une horloge (rond).",
  "4. Dessin libre.", "DÉFI. Assiette, horloge, couvercle."])
