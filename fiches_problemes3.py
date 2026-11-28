# -*- coding: utf-8 -*-
"""Le Cahier — Problèmes CP : les 5 fiches manquantes pour arriver à 10."""

P3 = []
def d(niveau, domaine, titre, memo, exos, defi, corrige):
    P3.append({"niveau": niveau, "matiere": "Problèmes", "domaine": domaine,
               "titre": titre, "memo": memo, "exos": exos, "defi": defi,
               "corrige": corrige})

# ─────────────────────────────────────────────────────────────
d("CP", "Résolution", "Il en manque",
  ["Pour savoir combien il manque, je complète jusqu'au nombre voulu.",
   "Je peux le faire en comptant sur mes doigts : 7… 8, 9, 10 → il manque 3.",
   "Je vérifie : 7 + 3 = 10. C'est bon."],
  [{"c": "Il faut 10 craies. J'en ai 7. Combien en manque-t-il ?",
    "items": ["Compte sur tes doigts à partir de 7 jusqu'à 10.\nJ'écris : 7 + ... = 10"]},
   {"c": "Il faut 8 assiettes. Il n'y en a que 5 sur la table. Combien en manque-t-il ?",
    "items": ["J'écris : 5 + ... = 8"]},
   {"c": "Dans la boîte, il faut 9 crayons. Il y en a 6. Combien en manque-t-il ?",
    "items": [""]},
   {"c": "Le puzzle a 12 pièces. Il en manque 4. Combien de pièces reste-t-il ?",
    "items": ["Attention : ici on te donne ce qui manque, pas ce qui reste."]}],
  "Demande à un adulte de cacher des objets sous un bol : devine combien il en a caché, puis vérifie.",
  ["1. 7 + 3 = 10 → il manque 3 craies.",
   "2. 5 + 3 = 8 → il manque 3 assiettes.",
   "3. 6 + 3 = 9 → il manque 3 crayons.",
   "4. 12 − 4 = 8 → il reste 8 pièces. (Piège : la question ne demande pas ce qui manque.)"])

# ─────────────────────────────────────────────────────────────
d("CP", "Comparaison", "Qui en a le plus ?",
  ["Pour comparer deux nombres, je regarde lequel est le plus grand.",
   "Le signe > veut dire « plus grand que ». Le signe < veut dire « plus petit que ».",
   "Exemple : 8 < 12 veut dire 8 est plus petit que 12."],
  [{"c": "Amina a 8 mangues. Saïd a 12 mangues. Qui en a le plus ?",
    "items": ["Entoure la bonne réponse :   Amina   ·   Saïd"]},
   {"c": "Complète avec < ou > :",
    "items": ["6 .... 9        11 .... 8        15 .... 15        7 .... 2"]},
   {"c": "Dans la classe, il y a 14 filles et 11 garçons. Qui est le plus nombreux ?",
    "items": [""]},
   {"c": "Deux élèves portent des galets : Lina en a 9, Youssouf en a 6. Combien Lina en a-t-elle de plus ?",
    "items": ["Rends les deux tas égaux en barrant les galets en trop."]}],
  "Joue à la bataille avec un jeu de cartes : celui qui a le plus grand nombre gagne les deux cartes.",
  ["1. Saïd (12 > 8).",
   "2. 6 < 9 · 11 > 8 · 15 = 15 · 7 > 2",
   "3. Les filles (14 > 11).",
   "4. 9 − 6 = 3 → Lina en a 3 de plus."])

# ─────────────────────────────────────────────────────────────
d("CP", "Résolution", "Les paquets de dix",
  ["Une dizaine, c'est un paquet de 10.",
   "Quand on compte beaucoup d'objets, on fait des paquets de dix.",
   "2 paquets de dix font 20. 3 paquets de dix font 30."],
  [{"c": "Il y a 3 paquets de 10 crayons. Combien de crayons en tout ?",
    "items": ["10 + 10 + 10 = ...."]},
   {"c": "Le marchand range 40 bonbons en paquets de 10. Combien de paquets ?",
    "items": ["Entoure les paquets : 10 · 10 · 10 · 10"]},
   {"c": "Il y a 2 dizaines et 7 objets seuls. Combien d'objets en tout ?",
    "items": [".... + .... = ...."]},
   {"c": "Compte les allumettes : 1 paquet de 10, 1 paquet de 10, et 5 allumettes seules.",
    "items": [""]}],
  "Compte les objets de la maison en faisant des paquets de dix (bouchons, cuillères, boutons).",
  ["1. 10 + 10 + 10 = 30 crayons.",
   "2. 40 = 4 paquets de 10.",
   "3. 20 + 7 = 27 objets.",
   "4. 10 + 10 + 5 = 25 allumettes."])

# ─────────────────────────────────────────────────────────────
d("CP", "Résolution", "Payer et compter",
  ["Les pièces que je connais : 1 €, 2 €, 5 €.",
   "Pour payer juste, je prends les pièces qui font le prix.",
   "Si je paye plus que le prix, on me rend de l'argent."],
  [{"c": "Un cahier coûte 6 €. Je paye avec une pièce de 5 € et une pièce de 2 €. Combien me rend-on ?",
    "items": ["5 + 2 = ....       .... − 6 = ...."]},
   {"c": "Une gomme coûte 3 €. Quelle(s) pièce(s) prends-tu pour payer juste ?",
    "items": ["Entoure :   1 €  ·  2 €  ·  5 €"]},
   {"c": "J'ai une pièce de 2 € et deux pièces de 1 €. Combien ai-je d'argent ?",
    "items": [""]},
   {"c": "Un pain coûte 2 €. J'achète deux pains. Combien je paie ?",
    "items": ["2 + 2 = ...."]}],
  "Avec un adulte, joue à la marchande : mets des prix sous des objets et paye avec de vraies pièces.",
  ["1. 5 + 2 = 7, puis 7 − 6 = 1 → on me rend 1 €.",
   "2. 3 € = 1 € + 2 € (la pièce de 5 € serait trop grande).",
   "3. 2 + 1 + 1 = 4 €.",
   "4. 2 + 2 = 4 €."])

# ─────────────────────────────────────────────────────────────
d("CP", "Résolution", "Dessiner pour trouver",
  ["Quand je ne trouve pas tout de suite, je fais un dessin.",
   "Un rond pour chaque objet, un trait pour chaque personne : je vois la réponse.",
   "Le dessin ne sert pas à décorer : il sert à compter."],
  [{"c": "Il y a 4 tables. Sur chaque table, 2 enfants. Combien d'enfants en tout ?",
    "items": ["Dessine 4 ronds (les tables), puis 2 points par rond.\nCompte les points."]},
   {"c": "J'ai 9 images. J'en donne 4 à mon frère. Combien m'en reste-t-il ?",
    "items": ["Dessine 9 points, puis barre ceux que tu donnes."]},
   {"c": "La maîtresse partage 8 feutres entre 2 groupes. Combien de feutres par groupe ?",
    "items": ["Dessine 8 points et fais 2 tas égaux."]},
   {"c": "Il y a 5 vélos dans la cour. Combien de roues en tout ?",
    "items": ["Un vélo a 2 roues. Dessine-les."]}],
  "Prends des bouchons et invente un problème à quelqu'un de ta famille : il doit le résoudre en dessinant.",
  ["1. 2 + 2 + 2 + 2 = 8 enfants (ou 4 × 2).",
   "2. 9 − 4 = 5 images.",
   "3. 4 + 4 = 8 → 4 feutres par groupe.",
   "4. 2 + 2 + 2 + 2 + 2 = 10 roues (ou 5 × 2)."])
