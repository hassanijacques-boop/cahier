# -*- coding: utf-8 -*-
"""Fiches supplémentaires — CP (+8) et CE1 (+15)."""

F5 = []
def f(niveau, matiere, domaine, titre, memo, exos, defi, corrige):
    F5.append({"id": "x%d" % (len(F5)+1), "niveau": niveau, "matiere": matiere,
               "domaine": domaine, "titre": titre, "memo": memo, "exos": exos,
               "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}

# ═══════════ CP (+8) ═══════════
f("CP","Français","Les sons","Entendre le son [i]",
 ["Le son [i] s'écrit avec la lettre i.", "On l'entend dans : lit, ami, souris, ile.", "Il peut s'écrire aussi « y » : stylo."],
 [E("Entoure les mots où on entend [i].", "lit – table – ami – vélo – souris"),
  E("Complète avec i.", "a) l__t   b) am__   c) s__   d) p__x"),
  E("Écris deux mots avec le son [i].", "")],
 "Cherche trois animaux dont le nom contient le son [i].", ["1. lit, ami, souris", "2. a) lit — b) ami — c) si — d) prix", "3. Exemples : lit, ami.", "DÉFI. Souris, crocodile, hippopotame."])

f("CP","Français","Les sons","Entendre le son [ou]",
 ["Le son [ou] s'écrit o + u.", "On l'entend dans : loup, poule, roue, mou.", "Attention : on et ou sont différents."],
 [E("Entoure les mots où on entend [ou].", "loup – main – poule – table – roue"),
  E("Complète avec ou.", "a) l__p   b) p__le   c) r__e"),
  E("Lis à voix haute et recopie.", "loup, poule, roue")],
 "Trouve trois mots avec le son [ou] dans ta cuisine.", ["1. loup, poule, roue", "2. a) loup — b) poule — c) roue", "3. Recopie fidèle.", "DÉFI. Fourchette, couteau, moulin."])

f("CP","Français","Vocabulaire","Les jours de la semaine",
 ["Il y a sept jours : lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche.", "L'école a lieu du lundi au vendredi.", "Le dimanche est un jour de repos."],
 [E("Écris les jours dans l'ordre.", ""),
  E("Quel jour vient après ?", "a) lundi → ....... b) jeudi → ....... c) samedi → ......."),
  E("Quels jours n'y a-t-il pas école ?", "")],
 "Écris ce que tu fais le mercredi après-midi.", ["1. lundi, mardi, mercredi, jeudi, vendredi, samedi, dimanche", "2. a) mardi — b) vendredi — c) dimanche", "3. Samedi et dimanche.", "DÉFI. Réponse libre."])

f("CP","Français","Vocabulaire","Les couleurs",
 ["Les couleurs : rouge, bleu, jaune, vert, orange, violet, noir, blanc.", "Le rouge, le bleu et le jaune sont les couleurs primaires.", "Bleu + jaune = vert."],
 [E("De quelle couleur est… ?", "a) une tomate → ....... b) le ciel → ....... c) une feuille → ......."),
  E("Mélange bleu et jaune : quelle couleur obtiens-tu ?", ""),
  E("Écris le nom de deux couleurs que tu aimes.", "")],
 "Trouve trois objets de ta chambre et donne leur couleur.", ["1. a) rouge — b) bleu — c) vert", "2. Vert.", "3. Réponse libre.", "DÉFI. Vérifier la correspondance objet/couleur."])

f("CP","Découverte du monde","Les animaux","Les animaux de la ferme",
 ["À la ferme : vache, poule, cochon, mouton, cheval, canard.", "La vache donne du lait, la poule des œufs, le mouton de la laine.", "Chaque animal a un cri."],
 [E("Qui donne quoi ?", "a) la vache → ....... b) la poule → ....... c) le mouton → ......."),
  E("Quel animal caquette ?", "la vache – le canard – la poule"),
  E("Cite trois animaux de la ferme.", "")],
 "Imite le cri de trois animaux de la ferme pour un adulte.", ["1. a) du lait — b) des œufs — c) de la laine", "2. La poule.", "3. Vache, poule, cochon (ou autres).", "DÉFI. Vérifier la reconnaissance auditive."])

f("CP","Maths","Les nombres","Compter jusqu'à 20",
 ["Après 10 viennent 11, 12, 13… jusqu'à 20.", "11 = 10 + 1 ; 15 = 10 + 5 ; 20 = 2 dizaines.", "On peut compter en avançant de 1 en 1."],
 [E("Compte de 10 à 20 et écris les nombres.", ""),
  E("Quel nombre vient après ?", "a) 12 → ....... b) 16 → ....... c) 19 → ......."),
  E("Combien font 10 + 5 ?", "")],
 "Compte les objets de la table jusqu'à 20 et écris le nombre.", ["1. 10 11 12 13 14 15 16 17 18 19 20", "2. a) 13 — b) 17 — c) 20", "3. 15", "DÉFI. Vérifier le comptage."])

f("CP","Maths","Grandeurs","Plus grand, plus petit",
 ["On compare des tailles, des masses, des quantités.", "Plus grand que : >. Plus petit que : <. Égal : =.", "On peut comparer en alignant les objets."],
 [E("Qui est le plus grand ?", "un chat – un cheval – une souris"),
  E("Compare avec > ou <.", "a) 7 ..... 4   b) 3 ..... 8   c) 5 ..... 5"),
  E("Range du plus petit au plus grand.", "9 – 2 – 6 – 4")],
 "Range trois objets de ta chambre du plus petit au plus grand.", ["1. Le cheval.", "2. a) 7 > 4 — b) 3 < 8 — c) 5 = 5", "3. 2 – 4 – 6 – 9", "DÉFI. Vérifier l'ordre."])

f("CP","Maths","Se repérer","Devant, derrière, entre",
 ["Devant : face à soi. Derrière : dans le dos. Entre : au milieu de deux choses.", "Sur, sous, dans : autres positions.", "On peut se repérer avec des objets."],
 [E("Complète.", "a) Le nez est ..... le visage. b) Les cheveux sont ..... la tête."),
  E("Où est le crayon ? Il est ..... la trousse (dans / devant).", ""),
  E("Place trois objets : le premier, le deuxième entre les deux, le troisième.")],
 "Décris où se trouve ton lit par rapport à la porte, avec trois positions.", ["1. a) sur — b) sur", "2. dans", "3. Vérifier la disposition.", "DÉFI. Vérifier l'usage correct des mots de position."])

# ═══════════ CE1 (+15) ═══════════
f("CE1","Français","Les sons","Le son [ch]",
 ["Le son [ch] s'écrit c + h : chat, cheval, niche.", "On le trouve au début, au milieu ou à la fin.", "Attention : « ch » se prononce parfois [k] (chœur)."],
 [E("Entoure les mots avec le son [ch].", "chat – table – cheval – lune – niche"),
  E("Complète avec ch.", "a) __at   b) __eval   c) ni__e"),
  E("Écris trois mots contenant [ch].", "")],
 "Trouve trois mots avec le son [ch] dans ta cuisine.", ["1. chat, cheval, niche", "2. a) chat — b) cheval — c) niche", "3. Exemples : chat, cheval.", "DÉFI. Cuillère, chocolat, chaussette."])

f("CE1","Français","Grammaire","Les articles",
 ["Les articles définis : le, la, les. Ils désignent un être ou une chose connus.", "Les articles indéfinis : un, une, des. Ils désignent un être ou une chose non précisés.", "Ils s'accordent en genre et en nombre."],
 [E("Classe : défini ou indéfini.", "a) le chat → ....... b) une fleur → ....... c) les enfants → ....... d) des livres → ......." ),
  E("Complète avec le, la, les.", "a) ..... soleil brille. b) ..... lune est ronde. c) ..... étoiles brillent."),
  E("Écris le pluriel.", "a) le chat → ....... b) une école → .......")],
 "Écris trois phrases avec trois articles différents.", ["1. a) défini — b) indéfini — c) défini — d) indéfini", "2. a) Le — b) La — c) Les", "3. a) les chats — b) des écoles", "DÉFI. Vérifier l'accord des articles."])

f("CE1","Français","Grammaire","L'adjectif",
 ["L'adjectif donne une précision sur le nom : grand, rouge, joyeux.", "Il s'accorde avec le nom.", "On peut le supprimer : « le chat noir » → « le chat »."],
 [E("Souligne les adjectifs.", "a) une petite maison b) le chien fidèle c) des fleurs jaunes"),
  E("Accorde l'adjectif.", "a) une (grand) fille → ....... b) des (petit) chats → ......." ),
  E("Ajoute un adjectif à chaque nom.", "a) un ..... livre b) une ..... nuit")],
 "Décris ton animal préféré avec trois adjectifs.", ["1. a) petite — b) fidèle — c) jaunes", "2. a) grande — b) petits", "3. Exemples : un gros livre, une nuit calme.", "DÉFI. Vérifier l'accord."])

f("CE1","Français","Conjugaison","Le futur proche",
 ["Le futur proche = aller au présent + infinitif.", "Je vais manger, tu vas partir, il va venir.", "Il exprime une action qui va se passer bientôt."],
 [E("Conjugue au futur proche.", "a) je (manger) ......... b) nous (partir) ......... c) ils (arriver) ........."),
  E("Transforme au futur proche.", "« Je mange une pomme. » → ......."),
  E("Complète avec aller au présent.", "a) Je ..... à l'école. b) Vous ..... partir.")],
 "Écris trois phrases sur ce que tu vas faire ce soir.", ["1. a) je vais manger — b) nous allons partir — c) ils vont arriver", "2. Je vais manger une pomme.", "3. a) vais — b) allez", "DÉFI. Vérifier aller + infinitif."])

f("CE1","Maths","Numération","Les nombres jusqu'à 100",
 ["Deux chiffres : dizaines et unités. 47 = 4 dizaines + 7 unités.", "On lit : quarante-sept.", "On peut compter de 10 en 10."],
 [E("Décompose.", "a) 56 = ..... + ..... b) 80 = ..... + ....."),
  E("Écris en chiffres.", "a) soixante-trois → ....... b) quatre-vingt-dix → ......."),
  E("Range du plus petit au plus grand.", "72 – 27 – 90 – 45")],
 "Compte de 10 en 10 de 0 à 100 et écris la suite.", ["1. a) 50 + 6 — b) 80 + 0", "2. a) 63 — b) 90", "3. 27 – 45 – 72 – 90", "DÉFI. 0 10 20 30 40 50 60 70 80 90 100."])

f("CE1","Maths","Calcul","Les doubles",
 ["Le double, c'est le nombre ajouté à lui-même : le double de 7 = 7 + 7 = 14.", "Les doubles utiles : 5+5=10, 6+6=12, 8+8=16.", "On s'en sert pour calculer vite."],
 [E("Calcule les doubles.", "a) 4 → ....... b) 9 → ....... c) 12 → ......."),
  E("Calcule.", "a) 15 + 15 = ....... b) 20 + 20 = ......."),
  E("Le double de 25 ?", "")],
 "Trouve trois doubles que tu connais par cœur.", ["1. a) 8 — b) 18 — c) 24", "2. a) 30 — b) 40", "3. 50", "DÉFI. Exemples : 5+5, 10+10, 6+6."])

f("CE1","Maths","Mesures","La monnaie",
 ["1 euro = 100 centimes.", "Les pièces : 1, 2, 5, 10, 20, 50 centimes, 1 et 2 euros.", "Les billets : 5, 10, 20, 50, 100 euros."],
 [E("Combien de pièces de 50 c pour 1 € ?", ""),
  E("Tu paies 2 € 30 avec 5 €. Combien te rend-on ?", ""),
  E("Convertis.", "a) 3 € = ....... centimes b) 250 c = ....... €")],
 "Tu as 10 € et tu achètes deux articles à 3 € 50. Combien reste-t-il ?", ["1. 2 pièces.", "2. 5 € − 2,30 € = 2,70 €.", "3. a) 300 — b) 2,50 €", "DÉFI. 10 − 7 = 3 €."])

f("CE1","Maths","Mesures","Lire l'heure",
 ["Une journée = 24 heures. Une heure = 60 minutes.", "La petite aiguille indique les heures, la grande les minutes.", "Quand la grande est sur 12 : heure pile. Sur 6 : et demie. Sur 3 : et quart."],
 [E("Quelle heure ?", "a) grande sur 12, petite sur 4 → ....... b) grande sur 6, petite sur 2 → ......." ),
  E("Combien de minutes dans une heure ?", ""),
  E("Il est 7 h 30. Quelle heure sera-t-il 30 minutes plus tard ?", "")],
 "Note l'heure à laquelle tu te lèves et à laquelle tu arrives à l'école. Calcule la durée.", ["1. a) 4 h — b) 2 h 30", "2. 60 minutes.", "3. 8 h.", "DÉFI. Vérifier la soustraction des heures."])

f("CE1","Maths","Mesures","Le calendrier",
 ["Une année = 12 mois = 365 jours (366 les années bissextiles).", "Une semaine = 7 jours.", "Pour se repérer, on utilise le calendrier."],
 [E("Combien de jours en février (année normale) ?", ""),
  E("Quel mois a 31 jours ?", "avril – juillet – novembre"),
  E("Combien de jours en avril ?", "")],
 "Compte combien de jours il reste avant ton anniversaire.", ["1. 28 jours.", "2. Juillet.", "3. 30 jours.", "DÉFI. Vérifier le calcul avec le calendrier."])

f("CE1","Sciences","Le vivant","Les animaux et leurs petits",
 ["Chaque animal a un nom pour son petit : chien → chiot, chat → chaton.", "Les mammifères allaitent leurs petits.", "Les oiseaux élèvent leurs petits dans un nid."],
 [E("Associe.", "vache – jument – brebis – truie → veau / poulain / agneau / porcelet"),
  E("Quel est le petit de la poule ?", ""),
  E("Comment appelle-t-on le petit du chien ?", "")],
 "Trouve le nom du petit de trois animaux que tu connais.", ["1. vache → veau · jument → poulain · brebis → agneau · truie → porcelet", "2. Le poussin.", "3. Le chiot.", "DÉFI. Vérifier les noms."])

f("CE1","Sciences","L'environnement","Le recyclage",
 ["Trier permet de recycler : papier, plastique, verre, métal.", "Le bac jaune : carton, plastique, métal. Le bac à verre : bouteilles.", "Recycler économise les ressources."],
 [E("Dans quel bac ?", "a) une bouteille en verre → ....... b) une boîte de conserve → ....... c) une revue → ......." ),
  E("Que devient le papier recyclé ?", ""),
  E("Cite deux raisons de trier.", "")],
 "Compte le nombre de poubelles différentes chez toi et écris leur rôle.", ["1. a) bac à verre — b) bac jaune — c) bac jaune", "2. Du nouveau papier.", "3. Économiser les ressources et protéger la nature.", "DÉFI. Vérifier la pertinence."])

f("CE1","Sciences","Le vivant","Les saisons",
 ["Quatre saisons : printemps, été, automne, hiver.", "Les jours sont plus longs en été, plus courts en hiver.", "Chaque saison a ses effets sur les plantes et les animaux."],
 [E("Range les saisons dans l'ordre de l'année.", ""),
  E("En quelle saison les arbres perdent-ils leurs feuilles ?", ""),
  E("Quelle est la saison la plus froide ?", "")],
 "Décris ce qui change dans la nature entre l'été et l'hiver à Mayotte.", ["1. printemps, été, automne, hiver", "2. En automne.", "3. L'hiver.", "DÉFI. À Mayotte : saison des pluies / saison sèche."])

f("CE1","Questionner le monde","Le corps","Le corps humain",
 ["Le corps a une tête, un tronc et des membres.", "Les cinq sens : vue, ouïe, goût, odorat, toucher.", "Les organes internes : cœur, poumons, estomac."],
 [E("Associe le sens et l'organe.", "vue – ouïe – goût → yeux / oreilles / langue"),
  E("Où se trouve le cœur ?", ""),
  E("Cite trois parties du corps.", "")],
 "Compte combien de fois tu respires en une minute.", ["1. vue → yeux · ouïe → oreilles · goût → langue", "2. Dans la poitrine, à gauche.", "3. Tête, bras, jambe (ou autres).", "DÉFI. Environ 15 à 20 respirations."])

f("CE1","Questionner le monde","Les métiers","Les métiers",
 ["Chaque métier a un rôle utile.", "Certains métiers soignent, d'autres construisent, d'autres nourrissent.", "Pour exercer un métier, on apprend souvent plusieurs années."],
 [E("Qui fait quoi ?", "boulanger – médecin – facteur → soigner / faire le pain / distribuer le courrier"),
  E("Quel est le métier de tes parents ?", ""),
  E("Cite trois métiers que tu connais.", "")],
 "Choisis un métier et écris trois phrases sur ce qu'il faut faire pour l'exercer.", ["1. boulanger → faire le pain · médecin → soigner · facteur → distribuer", "2. Réponse libre.", "3. Réponse libre.", "DÉFI. Vérifier la cohérence."])

f("CE1","Questionner le monde","Les transports","Les transports",
 ["On se déplace à pied, à vélo, en voiture, en bus, en train, en bateau, en avion.", "Certains transports sont rapides, d'autres lents.", "Il faut respecter le code de la route."],
 [E("Classe du plus lent au plus rapide.", "vélo – avion – marche – voiture"),
  E("Quel transport va sur l'eau ?", ""),
  E("Cite deux règles de sécurité à vélo.", "")],
 "Écris comment tu viens à l'école et combien de temps cela prend.", ["1. marche – vélo – voiture – avion", "2. Le bateau (et la pirogue).", "3. Casque, éclairage, freins.", "DÉFI. Vérifier la réponse."])
