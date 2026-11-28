# -*- coding: utf-8 -*-
"""Fiches Compréhension — 3 de plus par niveau."""

FB = []
def f(niveau, titre, texte, vocab, memo, exos, defi, corrige):
    FB.append({"id": "r%d" % (len(FB)+1), "niveau": niveau, "matiere": "Compréhension",
               "domaine": "Lecture", "titre": titre, "texte": texte, "vocab": vocab,
               "memo": memo, "exos": exos, "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}
M = ["La réponse est parfois écrite dans le texte, parfois il faut la déduire.",
     "Cherche les indices et les mots de temps.",
     "Réponds par une phrase complète."]

# ══════════ CE1 ══════════
f("CE1","La poule et le poussin",
 "La poule grise a sept poussins. Chaque matin, elle gratte la terre pour trouver des graines. "
 "Le plus petit reste toujours derrière. Un jour, il s'éloigne trop. La poule l'appelle : "
 "« Cot, cot, cot ! » Le poussin accourt. Depuis, il reste tout près de sa mère.",
 "gratter : remuer la terre · accourir : venir en courant",
 M,
 [E("Combien de poussins a la poule ?", ""), E("Que fait la poule chaque matin ?", ""),
  E("Pourquoi la poule appelle-t-elle ? (à déduire)", ""), E("Que fait le poussin à la fin ?", ""),
  E("Et toi, as-tu déjà perdu quelqu'un de vue ? Raconte.", "")],
 "Écris trois phrases pour raconter la journée du plus petit poussin.",
 ["1. Sept poussins.", "2. Elle gratte la terre pour trouver des graines.",
  "3. Parce que le petit s'est éloigné et qu'elle veut le faire revenir.",
  "4. Il accourt et reste près de sa mère.", "5. Réponse libre.",
  "DÉFI. Vérifier la cohérence avec l'histoire."])

f("CE1","Le vélo de Saïd",
 "Saïd a reçu un vélo rouge pour son anniversaire. Il ne sait pas encore en faire. "
 "Son grand frère le tient par la selle. Après trois jours, Saïd pédale seul. "
 "Il tombe une fois, se relève, et repart. Le soir, il montre ses genoux écorchés "
 "à sa mère, très fier.",
 "la selle : le siège du vélo · écorché : légèrement blessé",
 M,
 [E("Qu'a reçu Saïd ?", ""), E("Qui l'aide au début ?", ""),
  E("Combien de temps lui faut-il pour pédaler seul ? (à déduire)", ""),
  E("Pourquoi est-il fier ? (à déduire)", ""),
  E("Et toi, quel sport as-tu appris difficilement ?", "")],
 "Raconte en trois phrases comment tu as appris quelque chose de difficile.",
 ["1. Un vélo rouge.", "2. Son grand frère.", "3. Trois jours.",
  "4. Parce qu'il a réussi malgré la chute.", "5. Réponse libre.",
  "DÉFI. Vérifier l'ordre chronologique."])

f("CE1","La pluie",
 "Le ciel est gris depuis le matin. Les enfants regardent par la fenêtre. Soudain, "
 "les premières gouttes tombent. En cinq minutes, la cour est mouillée. "
 "La maîtresse dit : « Nous ne sortirons pas cet après-midi. » Les enfants soupirent, "
 "puis sortent les jeux de société.",
 "soupirer : souffler en signe de déception",
 M,
 [E("Quel temps fait-il ?", ""), E("Que font les enfants au début ?", ""),
  E("Pourquoi ne sortent-ils pas ? (à déduire)", ""),
  E("Comment réagissent-ils ?", ""),
  E("Que fais-tu, toi, quand il pleut à la récréation ?", "")],
 "Écris trois phrases sur ce que tu aimes faire quand il pleut.",
 ["1. Le ciel est gris et il pleut.", "2. Ils regardent par la fenêtre.",
  "3. Parce que la cour est mouillée.", "4. Ils soupirent puis jouent aux jeux de société.",
  "5. Réponse libre.", "DÉFI. Vérifier la reformulation."])

# ══════════ CE2 ══════════
f("CE2","Le marché aux épices",
 "Au marché, une odeur forte attire Fatima. Sur l'étal, des petits tas de couleurs : "
 "du jaune, du rouge, du brun. La marchande lui explique : « Le jaune, c'est le curcuma. "
 "Le rouge, c'est le piment. Le brun, c'est la cannelle. » Fatima achète un peu de chaque. "
 "En rentrant, elle ouvre les sachets un par un et fait deviner les odeurs à son petit frère.",
 "un étal : la table du marchand · le curcuma : épice jaune",
 ["Un texte peut nommer des choses par leur couleur.",
  "Repère qui parle : les paroles sont entre guillemets.",
  "Cherche ce qui est vu, senti, entendu."],
 [E("Qu'est-ce qui attire Fatima ?", ""), E("Cite les trois épices et leur couleur.", ""),
  E("Pourquoi fait-elle deviner les odeurs ? (à déduire)", ""),
  E("Que fait-elle en rentrant ?", ""),
  E("Quelle épice préfères-tu ? Pourquoi ?", "")],
 "Décris en cinq phrases un marché que tu connais, avec trois odeurs.",
 ["1. Une odeur forte.", "2. Curcuma (jaune), piment (rouge), cannelle (brun).",
  "3. Parce qu'elle veut partager sa découverte, ou s'amuser avec lui.",
  "4. Elle ouvre les sachets et fait deviner les odeurs.", "5. Réponse libre.",
  "DÉFI. Vérifier les trois odeurs décrites."])

f("CE2","Le ballon",
 "Les enfants jouent au ballon sur le terrain. Soudain, le ballon passe par-dessus le mur "
 "et tombe dans la cour du voisin. Personne n'ose aller le chercher. Alors la plus petite, "
 "Amina, frappe à la porte. Le voisin sourit, lui rend le ballon et lui donne deux mangues. "
 "Amina revient en courant, très fière, le ballon sous le bras.",
 "oser : avoir le courage de faire",
 ["Un récit a souvent un petit problème et une solution.",
  "Repère qui agit : c'est le personnage principal.",
  "La fin donne souvent le sens de l'histoire."],
 [E("Où jouent les enfants ?", ""), E("Où tombe le ballon ?", ""),
  E("Pourquoi personne n'ose y aller ? (à déduire)", ""),
  E("Pourquoi Amina est-elle fière ? (à déduire)", ""),
  E("Qu'aurais-tu fait à sa place ?", "")],
 "Raconte l'histoire en cinq phrases, avec tes mots.",
 ["1. Sur le terrain.", "2. Dans la cour du voisin.",
  "3. Parce qu'ils ont peur de la réaction du voisin.", "4. Parce qu'elle a osé et réussi.",
  "5. Réponse libre.", "DÉFI. Vérifier que le récit conserve l'ordre."])

f("CE2","La bibliothèque",
 "Chaque mercredi, Ibrahim va à la bibliothèque. Il choisit toujours des livres sur les animaux. "
 "La bibliothécaire lui garde les nouveautés. Un mercredi, il n'y a personne : la bibliothèque est fermée. "
 "Sur la porte, un mot : « Fermé pour travaux. Réouverture dans quinze jours. » "
 "Ibrahim repart lentement. Il compte les jours sur son calendrier.",
 "les travaux : des réparations",
 ["Cherche les mots de temps : « chaque mercredi », « un mercredi », « quinze jours ».",
  "Un texte peut exprimer une déception sans le dire.",
  "Le dernier détail a souvent une importance."],
 [E("Que fait Ibrahim chaque mercredi ?", ""), E("Que lui garde la bibliothécaire ?", ""),
  E("Pourquoi la bibliothèque est-elle fermée ?", ""),
  E("Comment se sent Ibrahim ? Relève un indice.", ""),
  E("Que fais-tu, toi, quand tu attends quelque chose ?", "")],
 "Écris trois phrases pour raconter ce qu'Ibrahim fera à la réouverture.",
 ["1. Il va à la bibliothèque.", "2. Les nouveautés sur les animaux.",
  "3. Pour travaux.", "4. Déçu : il repart lentement et compte les jours.",
  "5. Réponse libre.", "DÉFI. Vérifier la cohérence."])

# ══════════ CM1 ══════════
f("CM1","Le pêcheur et le dauphin",
 "Chaque matin, Madi part en mer avant le lever du soleil. Un jour, un dauphin suit sa barque. "
 "Il nage à côté, comme s'il escortait le pêcheur. Madi rit et lui parle. Les jours suivants, "
 "le dauphin revient. Madi finit par l'attendre. Les autres pêcheurs se moquent de lui. "
 "Puis un matin, plus rien. Madi reste longtemps à regarder l'eau, silencieux.",
 "escorter : accompagner · une barque : petit bateau",
 ["Un texte peut raconter une relation qui se construit.",
  "Les sentiments se devinent par les gestes : « il l'attend », « il reste à regarder ».",
  "Un mot court peut résumer tout un état d'âme."],
 [E("Quand Madi part-il en mer ?", ""), E("Que fait le dauphin ?", ""),
  E("Pourquoi les pêcheurs se moquent-ils ? (à déduire)", ""),
  E("Pourquoi Madi reste-t-il silencieux à la fin ? (à déduire)", ""),
  E("Que penses-tu de cette relation ?", "")],
 "Écris trois phrases pour raconter la dernière rencontre entre Madi et le dauphin.",
 ["1. Avant le lever du soleil.", "2. Il nage à côté de la barque, comme s'il l'escortait.",
  "3. Parce qu'ils trouvent bizarre qu'il parle à un animal.",
  "4. Parce que le dauphin ne revient pas : il est triste et déçu.",
  "5. Réponse libre.", "DÉFI. Vérifier la cohérence émotionnelle."])

f("CM1","L'école d'autrefois",
 "Ma grand-mère me raconte son école. Les élèves écrivaient à la plume. Une tache d'encre "
 "et la page était perdue. Ils apprenaient par cœur des poèmes entiers. Le maître frappait "
 "avec une règle sur la table quand quelqu'un parlait. « Nous n'avions pas de livres d'images », "
 "dit-elle. Puis elle ajoute, après un silence : « Mais nous savions lire. »",
 "une plume : outil pour écrire à l'encre · le maître : l'enseignant",
 ["Un texte peut rapporter des paroles entre guillemets.",
  "Attention aux phrases courtes : elles portent souvent l'essentiel.",
  "Compare ce qui est décrit avec ce que tu connais."],
 [E("Avec quoi écrivaient les élèves ?", ""), E("Cite deux différences avec ton école.", ""),
  E("Pourquoi une tache d'encre était-elle grave ? (à déduire)", ""),
  E("Que signifie la dernière phrase ? (à déduire)", ""),
  E("Préférerais-tu l'école d'autrefois ? Explique.", "")],
 "Compare en cinq phrases l'école de ta grand-mère et la tienne.",
 ["1. Avec une plume et de l'encre.", "2. Pas de livres d'images ; on apprenait par cœur ; le maître frappait.",
  "3. Parce qu'on n'avait pas de quoi recommencer la page.",
  "4. Qu'apprendre à lire était l'essentiel, même sans confort.",
  "5. Réponse libre.", "DÉFI. Vérifier la comparaison explicite."])

f("CM1","Le puits du village",
 "Quand le puits était en panne, les femmes marchaient une heure pour trouver de l'eau. "
 "Elles portaient des seaux sur la tête. Les enfants allaient aussi, avec des bassines. "
 "Un jour, un ingénieur venu de la ville proposa une pompe. Personne ne le crut. "
 "Il fallut six mois, mais l'eau arriva au centre du village. Les femmes eurent soudain "
 "du temps. Certaines apprirent à lire.",
 "une pompe : machine pour faire monter l'eau · un ingénieur : spécialiste des machines",
 ["Cherche les conséquences : « donc », « c'est pourquoi », « soudain ».",
  "Un texte peut montrer l'effet d'un changement.",
  "Compare la situation avant et après."],
 [E("Combien de temps fallait-il pour trouver de l'eau ?", ""),
  E("Pourquoi personne ne croyait-il l'ingénieur ? (à déduire)", ""),
  E("Quel a été le résultat de la pompe ?", ""),
  E("Pourquoi les femmes ont-elles pu apprendre à lire ? (à déduire)", ""),
  E("Selon toi, quel est le plus grand changement apporté ?", "")],
 "Explique en cinq phrases pourquoi l'accès à l'eau change la vie d'un village.",
 ["1. Une heure.", "2. Parce que d'autres avaient déjà échoué, ou par méfiance.",
  "3. L'eau est arrivée au centre du village.", "4. Parce qu'elles avaient du temps libéré.",
  "5. Réponse libre, argumentée.", "DÉFI. Vérifier la chaîne de conséquences."])

# ══════════ CM2 ══════════
f("CM2","Le départ",
 "Le jour du départ, la famille s'est réveillée avant le jour. Les valises étaient prêtes depuis "
 "une semaine. La grand-mère est venue, elle a apporté des gâteaux pour le voyage. Personne n'a mangé. "
 "Sur le quai, il y avait beaucoup de monde. Le frère aîné partait pour la métropole, pour ses études. "
 "Il a promis d'appeler. La porte s'est fermée. La mère n'a pas pleuré devant lui.",
 "la métropole : la France d'Europe · un quai : lieu d'embarquement",
 ["Un texte peut raconter un moment précis, pas toute une vie.",
  "Les gestes disent souvent ce que les mots taisent.",
  "« Personne n'a mangé » : que veut dire ce détail ?"],
 [E("Quand la famille s'est-elle réveillée ?", ""), E("Pourquoi le frère part-il ?", ""),
  E("Pourquoi personne n'a-t-il mangé ? (à déduire)", ""),
  E("Pourquoi la mère ne pleure-t-elle pas devant lui ? (à déduire)", ""),
  E("Que ressentirais-tu à sa place ? Explique.", "")],
 "Écris trois phrases sur ce que la mère pense après la fermeture de la porte.",
 ["1. Avant le jour.", "2. Pour ses études, en métropole.",
  "3. Parce que l'émotion coupe l'appétit, le moment est trop fort.",
  "4. Pour ne pas l'inquiéter, ou pour se retenir devant lui.",
  "5. Réponse libre.", "DÉFI. Vérifier la cohérence émotionnelle."])

f("CM2","Le journal de classe",
 "Notre classe a décidé de créer un journal. Chacun a choisi un rôle : rédacteur, photographe, "
 "dessinateur. Nous avons interviewé le cuisinier de la cantine. Il nous a expliqué qu'il se levait "
 "à quatre heures du matin. Nous n'en revenions pas. Le premier numéro a été photocopié à cinquante "
 "exemplaires. Il a été vendu en dix minutes. Le deuxième a été plus difficile : les idées manquaient. "
 "Alors nous avons compris qu'un journal ne se fait pas tout seul.",
 "un rédacteur : celui qui écrit les articles · photocopier : reproduire",
 ["Un texte peut raconter une réussite puis une difficulté.",
  "Repère les mots de liaison : « alors », « puis », « mais ».",
  "La dernière phrase donne souvent la morale du récit."],
 [E("Qu'ont décidé les élèves ?", ""), E("Que leur a appris le cuisinier ?", ""),
  E("Pourquoi le premier numéro a-t-il été facile à vendre ? (à déduire)", ""),
  E("Que signifie la dernière phrase ? (à déduire)", ""),
  E("Aimerais-tu créer un journal ? Quel rôle choisirais-tu ?", "")],
 "Écris trois phrases pour annoncer le premier numéro de ton journal.",
 ["1. Créer un journal de classe.", "2. Qu'il se lève à quatre heures du matin.",
  "3. Parce que c'était une nouveauté, tout le monde en voulait.",
  "4. Qu'il faut du travail et des idées pour continuer, pas seulement l'enthousiasme.",
  "5. Réponse libre.", "DÉFI. Vérifier la pertinence de l'annonce."])

f("CM2","Le vieux pêcheur",
 "Il connaissait la mer mieux que personne. Il n'avait pas de sonde, pas de moteur, "
 "seulement ses yeux et sa mémoire. Il savait où passer selon le vent, où attendre la marée. "
 "Les jeunes pêcheurs riaient de sa barque. Puis les poissons ont disparu. Eux avaient les "
 "machines, mais ne trouvaient plus rien. Le vieux continua de pêcher un peu. Un matin, "
 "un jeune est venu lui demander où jeter son filet. Le vieux a répondu. Il n'a rien dit d'autre.",
 "une sonde : appareil pour mesurer la profondeur · la marée : mouvement de la mer",
 ["Un texte peut opposer deux savoirs : la technique et l'expérience.",
  "Cherche le retournement : « puis ».",
  "Le silence final peut être plus éloquent qu'une phrase."],
 [E("Quels outils le vieux pêcheur avait-il ?", ""), E("Pourquoi les jeunes riaient-ils ?", ""),
  E("Que s'est-il passé quand les poissons ont disparu ? (à déduire)", ""),
  E("Pourquoi le vieux ne dit-il rien d'autre ? (à déduire)", ""),
  E("Selon toi, la technique remplace-t-elle l'expérience ?", "")],
 "Explique en cinq phrases ce que ce texte veut nous apprendre.",
 ["1. Aucun : seulement ses yeux et sa mémoire.", "2. Parce que sa barque était vieille et simple.",
  "3. Les jeunes, malgré leurs machines, ne trouvaient plus de poissons, alors que le vieux savait encore.",
  "4. Parce qu'il n'a pas besoin de se justifier : il a simplement partagé son savoir.",
  "5. Réponse libre, argumentée.", "DÉFI. Vérifier la présence d'un argument et d'un exemple."])
