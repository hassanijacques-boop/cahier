# -*- coding: utf-8 -*-
"""CP — problèmes très simples et premières lectures. + série Inférences."""

FC = []
def p(titre, memo, exos, defi, corrige):
    FC.append({"id": "s%d" % (len(FC)+1), "niveau": "CP", "matiere": "Problèmes",
               "domaine": "Résolution", "titre": titre, "memo": memo,
               "exos": exos, "defi": defi, "corrige": corrige})
def c(titre, texte, vocab, memo, exos, defi, corrige):
    FC.append({"id": "s%d" % (len(FC)+1), "niveau": "CP", "matiere": "Compréhension",
               "domaine": "Lecture", "titre": titre, "texte": texte, "vocab": vocab,
               "memo": memo, "exos": exos, "defi": defi, "corrige": corrige})
E = lambda cc, *items: {"c": cc, "items": list(items)}

# ═══════ Problèmes CP ═══════
p("Mettre ensemble",
 ["Quand on met ensemble, on ajoute.", "On peut compter sur ses doigts.", "On écrit : 3 + 2 = 5."],
 [E("Compte et écris l'opération.", "Léa a 3 bonbons. Sa sœur lui en donne 2. Combien en a-t-elle ?"),
  E("Compte et écris l'opération.", "Il y a 4 filles et 3 garçons. Combien d'enfants ?")],
 "Prends 5 objets, ajoute 3 objets et compte.",
 ["1) Des bonbons. 2) Le total. 3) 3 et 2. 4) 3 + 2 = 5 bonbons.", "1) Des enfants. 2) Le total. 3) 4 et 3. 4) 4 + 3 = 7 enfants.",
  "DÉFI. Vérifier le comptage un à un."])

p("Enlever",
 ["Quand on enlève, on fait moins.", "On part du plus grand nombre.", "On écrit : 6 − 2 = 4."],
 [E("Compte et écris l'opération.", "Tom a 6 billes. Il en perd 2. Combien en reste-t-il ?"),
  E("Compte et écris l'opération.", "Il y a 8 oiseaux. 3 s'envolent. Combien en reste-t-il ?")],
 "Prends 7 objets, enlève-en 3 et compte ce qui reste.",
 ["1) Des billes. 2) Ce qui reste. 3) 6 et 2. 4) 6 − 2 = 4 billes.", "1) Des oiseaux. 2) Ce qui reste. 3) 8 et 3. 4) 8 − 3 = 5 oiseaux.",
  "DÉFI. Vérifier que le reste est plus petit que le départ."])

p("Combien en tout ?",
 ["« En tout » veut dire qu'on ajoute.", "On met les deux groupes ensemble.", "La réponse est un nombre plus grand."],
 [E("Résous.", "Dans la cour, 5 enfants jouent au ballon et 4 sautent à la corde. Combien d'enfants en tout ?"),
  E("Résous.", "Un panier a 6 mangues. On en ajoute 3. Combien en tout ?")],
 "Compte les enfants de ta classe par groupes de 5.",
 ["1) Des enfants. 2) Le total. 3) 5 et 4. 4) 5 + 4 = 9 enfants.", "1) Des mangues. 2) Le total. 3) 6 et 3. 4) 6 + 3 = 9 mangues.",
  "DÉFI. Vérifier le comptage."])

p("Partager en deux",
 ["Partager en deux, c'est faire deux parts égales.", "On donne autant à chacun.", "On vérifie que les deux parts sont pareilles."],
 [E("Résous.", "6 bonbons pour 2 enfants. Combien chacun ?"),
  E("Résous.", "8 crayons pour 2 tables. Combien par table ?")],
 "Partage 10 objets en deux tas égaux.",
 ["1) Des bonbons. 2) La part de chacun. 3) 6 et 2. 4) 6 ÷ 2 = 3 bonbons.", "1) Des crayons. 2) Le nombre par table. 3) 8 et 2. 4) 8 ÷ 2 = 4 crayons.",
  "DÉFI. 10 ÷ 2 = 5."])

p("Objets de la classe",
 ["On peut compter les objets autour de soi.", "On ajoute ou on enlève.", "On écrit l'opération."],
 [E("Compte et réponds.", "Il y a 7 crayons sur la table. On en prend 3. Combien en reste-t-il ?"),
  E("Compte et réponds.", "5 cahiers rouges et 4 cahiers bleus. Combien de cahiers ?")],
 "Compte les chaises de ta classe et écris le nombre.",
 ["1) Des crayons. 2) Ce qui reste. 3) 7 et 3. 4) 7 − 3 = 4 crayons.", "1) Des cahiers. 2) Le total. 3) 5 et 4. 4) 5 + 4 = 9 cahiers.",
  "DÉFI. Vérifier le comptage réel."])

# ═══════ Compréhension CP ═══════
c("Le chat de Mina",
 "Mina a un chat. Il s'appelle Minou. Minou dort sur le lit.",
 "dormir : se reposer les yeux fermés",
 ["Lis doucement, mot par mot.", "Cherche la réponse dans le texte.", "Réponds par une phrase."],
 [E("Comment s'appelle le chat ?", ""), E("Où dort Minou ?", ""), E("As-tu un animal ? Lequel ?", "")],
 "Dessine Minou et écris son nom.",
 ["1. Il s'appelle Minou.", "2. Sur le lit.", "3. Réponse libre.", "DÉFI. Vérifier le dessin et le prénom écrit."])

c("La plage",
 "Ali va à la plage. Il prend un seau. Il ramasse des coquillages.",
 "un seau : récipient pour porter",
 ["Lis chaque phrase.", "Les mots « seau » et « coquillages » sont dans le texte.", "Réponds avec les mots du texte."],
 [E("Où va Ali ?", ""), E("Que ramasse-t-il ?", ""), E("Que ramasses-tu à la plage ?", "")],
 "Écris trois objets que tu emportes à la plage.",
 ["1. À la plage.", "2. Des coquillages.", "3. Réponse libre.", "DÉFI. Vérifier l'écriture des mots."])

c("Le goûter",
 "Maman prépare le goûter. Il y a du pain et du chocolat. Léo mange tout.",
 "le goûter : le repas de l'après-midi",
 ["Lis le texte en entier.", "Cherche qui fait quoi.", "Réponds par une phrase courte."],
 [E("Qui prépare le goûter ?", ""), E("Que mange Léo ?", ""), E("Qu'aimes-tu au goûter ?", "")],
 "Écris ce que tu manges au goûter.",
 ["1. Maman.", "2. Du pain et du chocolat.", "3. Réponse libre.", "DÉFI. Vérifier la phrase complète."])

c("Il pleut",
 "Le ciel est gris. La pluie tombe. Les enfants restent dans la classe.",
 "gris : la couleur du ciel avant la pluie",
 ["Regarde le ciel dans le texte.", "Cherche qui reste à l'intérieur.", "Réponds avec une phrase."],
 [E("De quelle couleur est le ciel ?", ""), E("Qui reste dans la classe ?", ""), E("Que fais-tu quand il pleut ?", "")],
 "Dessine la pluie qui tombe.",
 ["1. Gris.", "2. Les enfants.", "3. Réponse libre.", "DÉFI. Vérifier le dessin."])

# ═══════ Inférences (5 niveaux × 2) ═══════
INF = [
 ("CP","Il sort son parapluie.",
  "Il sort son parapluie. Que va-t-il se passer ?",
  ["La réponse n'est pas écrite : il faut la deviner.", "Cherche un indice dans la phrase.", "Un parapluie sert quand il pleut."],
  ["Il va pleuvoir.", "Le manteau, les bottes, la capuche."],
  ["Il va pleuvoir."], "Trouve deux autres objets utiles quand il pleut."),
 ("CP","Elle met ses lunettes de soleil.",
  "Elle met ses lunettes de soleil. Quel temps fait-il ?",
  ["Cherche l'objet qui donne l'indice.", "Les lunettes de soleil servent quand il y a du soleil.", "Devine à partir de l'objet."],
  ["Il y a du soleil, il fait beau.", "Le maillot, le chapeau, la crème."],
  ["Il fait beau, il y a du soleil."], "Trouve deux objets pour la plage."),
 ("CE1","Le chien remue la queue.",
  "Le chien remue la queue quand son maître rentre. Que ressent le chien ?",
  ["Les sentiments ne sont pas toujours écrits.", "Cherche le geste : « remuer la queue ».", "Un chien qui remue la queue est content."],
  ["Il est content, heureux.", "Parce que son maître est rentré."],
  ["Le chien est content."], "Comment montre-t-on la joie sans parler ?"),
 ("CE1","Elle a les yeux qui piquent.",
  "Elle a les yeux qui piquent et elle bâille. Pourquoi ?",
  ["Deux indices : les yeux et le bâillement.", "On bâille quand on est fatigué.", "Relie les deux indices."],
  ["Parce qu'elle est fatiguée, elle a sommeil.", "Elle va se coucher."],
  ["Elle est fatiguée."], "Que faut-il faire quand on est fatigué ?"),
 ("CE2","Il n'y a plus de lait dans le frigo.",
  "Le frigo est vide. Il prend son sac et sort. Où va-t-il ?",
  ["Cherche l'objet qui donne l'indice : le sac.", "Pourquoi sort-on avec un sac quand le frigo est vide ?", "Devine le lieu."],
  ["Au marché ou au magasin.", "Du lait, du pain, des fruits."],
  ["Il va faire des courses."], "Écris la liste de courses qu'il aurait pu faire."),
 ("CE2","Les élèves rangent leurs cahiers.",
  "Les élèves rangent leurs cahiers et mettent leurs manteaux. Que va-t-il se passer ?",
  ["Cherche les deux gestes.", "On range et on met son manteau pour partir.", "Devine le moment."],
  ["La classe va se terminer, ils vont sortir.", "La sonnerie."],
  ["La classe va se terminer."], "Que font les élèves en sortant ?"),
 ("CM1","La maîtresse fronce les sourcils.",
  "La maîtresse fronce les sourcils et regarde le fond de la classe. Que se passe-t-il ?",
  ["Le visage donne un indice.", "Pourquoi regarde-t-elle le fond ?", "Devine l'émotion et la cause."],
  ["Elle est contrariée : quelqu'un bavarde ou fait du bruit.", "Personne ne parle."],
  ["Elle est mécontente, quelqu'un bavarde."], "Comment réagirais-tu à sa place ?"),
 ("CM1","Il relit trois fois la même phrase.",
  "Il relit trois fois la même phrase sans comprendre. Pourquoi ?",
  ["Cherche ce que fait le personnage.", "Relire trois fois montre une difficulté.", "Devine la cause."],
  ["Parce qu'il est fatigué, ou que la phrase est difficile.", "Il fait une pause."],
  ["Il est fatigué ou la phrase est difficile."], "Que fais-tu quand tu ne comprends pas ?"),
 ("CM2","Tout le monde se tait d'un coup.",
  "Dans la cour, tout le monde se tait d'un coup et regarde le ciel. Que se passe-t-il ?",
  ["Un silence soudain indique un événement.", "Pourquoi regarder le ciel ?", "Devine ce qu'on peut voir dans le ciel."],
  ["Un événement impressionnant : un avion, un orage, un arc-en-ciel.", "La surprise et la curiosité."],
  ["Quelque chose de surprenant dans le ciel."], "Décris une scène qui a fait taire toute une cour."),
 ("CM2","Elle sourit en lisant le message.",
  "Elle ouvre son téléphone, lit un message et sourit. Que contient le message ?",
  ["Le sourire est l'indice.", "Un message qui fait sourire.", "Devine sans inventer trop."],
  ["Une bonne nouvelle, un message d'un ami.", "La joie, la surprise."],
  ["Une bonne nouvelle."], "Écris le message qu'elle aurait pu recevoir."),
]

for niv, titre, texte, memo, exos, corrige, defi in INF:
    FC.append({"id": "s%d" % (len(FC)+1), "niveau": niv, "matiere": "Compréhension",
               "domaine": "Inférence", "titre": "Deviner : " + titre.split(".")[0][:38],
               "texte": texte, "vocab": None,
               "memo": memo,
               "exos": [{"c": "Que comprends-tu ?", "items": []},
                        {"c": "Quel indice t'a aidé ?", "items": []}],
               "defi": defi, "corrige": corrige + exos})
