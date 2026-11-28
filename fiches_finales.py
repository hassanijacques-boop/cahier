# -*- coding: utf-8 -*-
"""Dernier lot : 10 problèmes et 10 lectures par niveau."""

FD = []
def p(niveau, titre, memo, exos, defi, corrige):
    FD.append({"id": "t%d" % (len(FD)+1), "niveau": niveau, "matiere": "Problèmes",
               "domaine": "Résolution", "titre": titre, "memo": memo,
               "exos": exos, "defi": defi, "corrige": corrige})
def c(niveau, titre, texte, vocab, exos, defi, corrige):
    FD.append({"id": "t%d" % (len(FD)+1), "niveau": niveau, "matiere": "Compréhension",
               "domaine": "Lecture", "titre": titre, "texte": texte, "vocab": vocab,
               "memo": ["Lis le texte en entier avant de répondre.",
                        "Cherche les indices : ils sont dans les mots.",
                        "Réponds par une phrase complète."],
               "exos": exos, "defi": defi, "corrige": corrige})
E = lambda cc, *items: {"c": cc, "items": list(items)}

# ══════ Problèmes CP (+5) ══════
p("CP","Avec des images",
 ["On peut dessiner pour compter.", "Un rond = un objet.", "Puis on compte les ronds."],
 [E("Dessine puis réponds.", "Il y a 3 poules. 2 poules arrivent. Combien de poules ?"),
  E("Dessine puis réponds.", "Il y a 7 poissons. 3 partent. Combien restent ?")],
 "Dessine 5 étoiles, ajoute 2 étoiles, compte.",
 ["1) Des poules. 2) Le total. 3) 3 et 2. 4) 3 + 2 = 5 poules.", "1) Des poissons. 2) Ce qui reste. 3) 7 et 3. 4) 7 − 3 = 4 poissons.",
  "DÉFI. 5 + 2 = 7 étoiles."])

p("CP","Les doigts",
 ["On peut compter sur ses doigts.", "Une main = 5 doigts.", "Deux mains = 10 doigts."],
 [E("Réponds avec tes doigts.", "Tu lèves 4 doigts, puis 3. Combien en tout ?"),
  E("Réponds avec tes doigts.", "Tu lèves 9 doigts, tu en baisses 4. Combien restent ?")],
 "Combien de doigts dans ta classe si chaque élève lève une main ?",
 ["1) Des doigts. 2) Le total. 3) 4 et 3. 4) 4 + 3 = 7 doigts.", "1) Des doigts. 2) Ce qui reste. 3) 9 et 4. 4) 9 − 4 = 5 doigts.",
  "DÉFI. Nombre d'élèves × 5."])

p("CP","Plus ou moins",
 ["On compare deux nombres.", "Plus grand : >. Plus petit : <.", "On peut aligner les objets."],
 [E("Compare avec > ou <.", "a) 6 ..... 4   b) 3 ..... 8   c) 5 ..... 5"),
  E("Qui a le plus ?", "Léa a 7 billes, Tom a 9 billes.")],
 "Range trois nombres de ta famille du plus petit au plus grand.",
 ["1. a) 6 > 4 — b) 3 < 8 — c) 5 = 5", "2. Tom (9 > 7).", "DÉFI. Vérifier l'ordre."])

p("CP","Le double",
 ["Le double, c'est deux fois le même nombre.", "Le double de 2, c'est 2 + 2 = 4.", "On peut le voir avec deux mains."],
 [E("Calcule le double.", "a) 3 → ....... b) 5 → ....... c) 4 → ......."),
  E("J'ai 6 billes. Combien en ai-je si je double ?", "")],
 "Trouve le double de 10 avec tes doigts.",
 ["1. a) 6 — b) 10 — c) 8", "2. 12 billes.", "DÉFI. 20."])

p("CP","La moitié",
 ["La moitié, c'est quand on partage en deux parts égales.", "La moitié de 6, c'est 3.", "Les deux parts sont pareilles."],
 [E("Calcule la moitié.", "a) 8 → ....... b) 10 → ....... c) 6 → ......."),
  E("Partage 10 bonbons en deux parts égales.", "")],
 "Partage 12 objets en deux tas égaux.",
 ["1. a) 4 — b) 5 — c) 3", "2. 5 bonbons chacun.", "DÉFI. 6 objets par tas."])

# ══════ Compréhension CP (+6) ══════
c("CP","Le coq",
 "Le coq chante le matin. Il réveille tout le village. Les enfants se lèvent.",
 "un coq : oiseau de la ferme · réveiller : faire sortir du sommeil",
 [E("Qui chante le matin ?", ""), E("Qui réveille-t-il ?", ""), E("Que font les enfants ?", ""), E("À quelle heure te lèves-tu ?", "")],
 "Dessine le coq et écris son nom.", ["1. Le coq.", "2. Tout le village.", "3. Ils se lèvent.", "4. Réponse libre.", "DÉFI. Vérifier le dessin."])

c("CP","La mangue",
 "Papa rapporte des mangues. Elles sont jaunes. J'en mange une.",
 "une mangue : fruit jaune et sucré",
 [E("Qui rapporte les mangues ?", ""), E("De quelle couleur sont-elles ?", ""), E("Que fait l'enfant ?", ""), E("Quel fruit aimes-tu ?", "")],
 "Écris le nom de trois fruits.", ["1. Papa.", "2. Jaunes.", "3. Il en mange une.", "4. Réponse libre.", "DÉFI. Vérifier l'orthographe."])

c("CP","Mon papa",
 "Mon papa travaille. Il rentre le soir. Il me fait un câlin.",
 "un câlin : un geste tendre",
 [E("Qui travaille ?", ""), E("Quand rentre-t-il ?", ""), E("Que fait-il en rentrant ?", ""), E("Que fais-tu avec ton papa ?", "")],
 "Écris une phrase sur ton papa.", ["1. Le papa.", "2. Le soir.", "3. Un câlin.", "4. Réponse libre.", "DÉFI. Vérifier la phrase complète."])

c("CP","Le vélo",
 "J'ai un vélo bleu. Je roule dans la rue. Je mets mon casque.",
 "un casque : protège la tête",
 [E("De quelle couleur est le vélo ?", ""), E("Où roule l'enfant ?", ""), E("Que met-il sur sa tête ?", ""), E("Sais-tu faire du vélo ?", "")],
 "Écris trois choses pour rouler sans danger.", ["1. Bleu.", "2. Dans la rue.", "3. Un casque.", "4. Réponse libre.", "DÉFI. Casque, freins, lumière."])

c("CP","La nuit",
 "Il fait noir. Les étoiles brillent. Je vais dormir.",
 "briller : faire de la lumière",
 [E("De quelle couleur est le ciel ?", ""), E("Que vois-tu dans le ciel ?", ""), E("Que va faire l'enfant ?", ""), E("À quelle heure dors-tu ?", "")],
 "Dessine la nuit avec des étoiles.", ["1. Noir.", "2. Des étoiles.", "3. Dormir.", "4. Réponse libre.", "DÉFI. Vérifier le dessin."])

c("CP","Les mains",
 "Je lave mes mains. Je prends du savon. Mes mains sont propres.",
 "du savon : sert à laver",
 [E("Que lave l'enfant ?", ""), E("Que prend-il ?", ""), E("Comment sont ses mains après ?", ""), E("Quand faut-il se laver les mains ?", "")],
 "Écris trois moments où tu te laves les mains.", ["1. Ses mains.", "2. Du savon.", "3. Propres.", "4. Réponse libre.", "DÉFI. Avant de manger, après les toilettes, en rentrant."])

# ══════ CE1 (+5) ══════
c("CE1","Le poisson rouge",
 "Nadia a un poisson rouge dans un bocal. Chaque matin, elle lui donne des miettes de pain. "
 "Un jour, le poisson ne mange pas. Nadia s'inquiète et appelle sa mère. Sa mère regarde l'eau, "
 "puis sourit : « Il n'a pas faim, il a assez mangé hier. »",
 "un bocal : récipient pour les poissons · des miettes : petits morceaux",
 [E("Que donne Nadia au poisson ?", ""), E("Pourquoi s'inquiète-t-elle ?", ""),
  E("Que comprend sa mère ? (à déduire)", ""), E("Que ferais-tu à sa place ?", "")],
 "Écris trois phrases sur un animal que tu as eu.", ["1. Des miettes de pain.", "2. Parce que le poisson ne mange pas.",
  "3. Que le poisson a déjà assez mangé.", "4. Réponse libre.", "DÉFI. Vérifier la cohérence."])

c("CE1","La rentrée",
 "Le cartable est prêt depuis la veille. Les chaussures sont neuves. Dans la cour, "
 "beaucoup d'enfants cherchent leur classe. Une maîtresse appelle : « CE1, par ici ! » "
 "Personne ne bouge. Alors un garçon lève la main et dit : « C'est nous. »",
 "la veille : le jour d'avant",
 [E("Quand le cartable est-il prêt ?", ""), E("Que cherchent les enfants ?", ""),
  E("Pourquoi personne ne bouge d'abord ? (à déduire)", ""), E("Que ressens-tu le jour de la rentrée ?", "")],
 "Raconte en trois phrases ton premier jour d'école.", ["1. La veille.", "2. Leur classe.",
  "3. Parce qu'ils n'osent pas, ou qu'ils ne savent pas encore.", "4. Réponse libre.", "DÉFI. Vérifier la chronologie."])

c("CE1","Le marché",
 "Le samedi, Aïcha accompagne sa mère au marché. Elle porte le panier. Sa mère achète "
 "des tomates, du poisson et du riz. Sur le chemin du retour, le panier est lourd. "
 "Aïcha le porte quand même, mais elle change souvent de main.",
 "un panier : récipient pour transporter",
 [E("Quand vont-elles au marché ?", ""), E("Que portent-elles ?", ""),
  E("Pourquoi Aïcha change-t-elle de main ? (à déduire)", ""), E("Que fait-on au marché ?", "")],
 "Écris trois choses que tu achètes au marché.", ["1. Le samedi.", "2. Un panier.",
  "3. Parce que le panier est lourd et lui fait mal.", "4. Réponse libre.", "DÉFI. Vérifier la pertinence."])

c("CE1","La tortue",
 "Sur le sentier, Yanis trouve une tortue. Elle est lente et cachée dans sa carapace. "
 "Il veut la garder. Sa sœur lui dit : « Elle a sa maison sur le dos, mais elle a besoin "
 "de dormir dans la terre. » Yanis la repose et la regarde partir.",
 "une carapace : la coquille de la tortue",
 [E("Où Yanis trouve-t-il la tortue ?", ""), E("Que veut-il faire ?", ""),
  E("Pourquoi doit-il la relâcher ? (à déduire)", ""), E("Que fais-tu quand tu trouves un animal ?", "")],
 "Explique en trois phrases pourquoi il faut laisser les animaux sauvages libres.",
 ["1. Sur le sentier.", "2. La garder.", "3. Parce qu'elle doit vivre dans la nature.", "4. Réponse libre.",
  "DÉFI. Vérifier la présence d'un argument."])

c("CE1","Le bébé",
 "La petite sœur de Safia est née lundi. Elle pleure souvent. Safia a peur de la prendre "
 "dans ses bras. Sa tante lui montre comment tenir la tête. Maintenant, Safia la porte "
 "et lui chante une chanson.",
 "tenir la tête : soutenir la tête du bébé",
 [E("Quand est née la petite sœur ?", ""), E("Pourquoi pleure-t-elle ?", ""),
  E("Pourquoi Safia a-t-elle peur d'abord ? (à déduire)", ""), E("Que fait-elle maintenant ?", "")],
 "Écris trois choses à faire avec un bébé.", ["1. Lundi.", "2. On ne le dit pas (elle pleure souvent).",
  "3. Parce qu'elle a peur de lui faire mal.", "4. Elle la porte et lui chante une chanson.",
  "DÉFI. Vérifier la pertinence."])

# ══════ CE2 (+5) ══════
c("CE2","Le jardin de l'école",
 "Derrière la classe, il y a un petit jardin. Les élèves y ont planté des tomates. "
 "Chaque matin, deux d'entre eux remplissent l'arrosoir. En trois semaines, les plants "
 "ont grandi. Un jour, les tomates ont disparu. Ce n'était pas un voleur : les poules "
 "du voisin étaient passées par-dessus le grillage.",
 "un arrosoir : récipient pour arroser · un grillage : clôture en fil de fer",
 [E("Où se trouve le jardin ?", ""), E("Qui remplit l'arrosoir ?", ""),
  E("Pourquoi les tomates ont-elles disparu ? (à déduire)", ""), E("Que faudrait-il faire pour protéger le jardin ?", "")],
 "Propose trois solutions pour protéger un jardin.", ["1. Derrière la classe.", "2. Deux élèves chaque matin.",
  "3. Les poules du voisin sont passées par-dessus le grillage.", "4. Réponse libre.",
  "DÉFI. Grillage plus haut, filet, clotûre."])

c("CE2","Le match",
 "L'équipe perd 2 à 0 à la mi-temps. Dans le vestiaire, personne ne parle. L'entraîneur "
 "n'engueule personne. Il demande seulement : « Qui veut marquer ? » Un garçon lève la main. "
 "Puis un autre. En seconde période, l'équipe marque trois fois et gagne.",
 "engueuler : gronder · un vestiaire : pièce où l'on se change",
 [E("Quel est le score à la mi-temps ?", ""), E("Que fait l'entraîneur ?", ""),
  E("Pourquoi l'équipe gagne-t-elle ? (à déduire)", ""), E("Que retiens-tu de cet entraîneur ?", "")],
 "Écris trois phrases sur une équipe qui a perdu puis gagné.", ["1. 2 à 0 pour l'adversaire.", "2. Il ne gronde personne et pose une question.",
  "3. Parce que les joueurs ont repris confiance et se sont proposés.", "4. Réponse libre.",
  "DÉFI. Vérifier la cohérence."])

c("CE2","La visite médicale",
 "Le médecin passe dans l'école. Chaque élève entre seul dans la salle. Il mesure, il pèse, "
 "il regarde les dents. Puis il demande : « Que manges-tu au petit-déjeuner ? » Beaucoup "
 "répondent : « Rien. » Alors le médecin explique pourquoi c'est important.",
 "une visite médicale : examen de santé",
 [E("Qui passe dans l'école ?", ""), E("Que fait le médecin ?", ""),
  E("Pourquoi pose-t-il cette question ? (à déduire)", ""), E("Que prends-tu au petit-déjeuner ?", "")],
 "Écris trois bonnes choses à manger le matin.", ["1. Le médecin.", "2. Il mesure, pèse, regarde les dents.",
  "3. Pour vérifier si les élèves mangent assez et bien.", "4. Réponse libre.",
  "DÉFI. Fruit, pain, lait, œuf."])

c("CE2","Le voyage",
 "Pour la première fois, Samira prend l'avion. À l'aéroport, elle serre la main de sa mère. "
 "Dans l'avion, elle regarde par le hublot : les maisons sont minuscules. Elle a un peu peur, "
 "puis elle rit. À l'arrivée, elle téléphone : « Maman, on dirait une carte ! »",
 "un hublot : petite fenêtre de l'avion",
 [E("Quel transport prend Samira ?", ""), E("Que voit-elle par le hublot ?", ""),
  E("Pourquoi rit-elle ? (à déduire)", ""), E("As-tu déjà pris l'avion ? Raconte.", "")],
 "Décris en trois phrases ce qu'on voit d'un avion.", ["1. L'avion.", "2. Les maisons minuscules.",
  "3. Parce que sa peur est passée et qu'elle trouve cela amusant.", "4. Réponse libre.",
  "DÉFI. Vérifier la cohérence."])

c("CE2","Le ballon perdu",
 "Le ballon de l'équipe est tombé dans le lagon. Personne ne sait nager assez loin. "
 "Alors un pêcheur passe avec sa pirogue et le repêche avec sa pagaie. Les enfants crient "
 "de joie. Le pêcheur sourit et repart sans rien dire.",
 "une pirogue : petit bateau traditionnel · repêcher : sortir de l'eau",
 [E("Où tombe le ballon ?", ""), E("Qui le récupère ?", ""),
  E("Pourquoi le pêcheur ne dit-il rien ? (à déduire)", ""), E("Que penses-tu de son geste ?", "")],
 "Explique en trois phrases pourquoi ce geste est généreux.", ["1. Dans le lagon.", "2. Un pêcheur en pirogue.",
  "3. Parce qu'il agit sans attendre de remerciement.", "4. Réponse libre.",
  "DÉFI. Vérifier la présence d'un argument."])

# ══════ CM1 (+5) ══════
c("CM1","La lettre",
 "Maïssa a reçu une lettre de sa cousine qui habite à Madagascar. L'écriture est penchée, "
 "le papier sent le vanille. Elle lit lentement, s'arrête, relit. Sa cousine raconte la mer, "
 "les marchés, l'école. À la fin, elle écrit : « J'espère que tu m'écriras aussi. » "
 "Maïssa prend une feuille et un stylo.",
 "penchée : inclinée · le vanille : parfum de vanille",
 [E("Qui écrit la lettre ?", ""), E("Que raconte la cousine ?", ""),
  E("Que décide Maïssa à la fin ? (à déduire)", ""), E("Préfères-tu écrire une lettre ou un message ? Pourquoi ?", "")],
 "Écris le début d'une lettre à un ami qui habite loin.", ["1. La cousine de Maïssa.", "2. La mer, les marchés, l'école.",
  "3. Elle décide de lui répondre.", "4. Réponse libre, argumentée.",
  "DÉFI. Vérifier la forme de la lettre (destinataire, salutation)."])

c("CM1","Le nouvel élève",
 "Un élève est arrivé en cours d'année. Il ne parlait pas français. Pendant deux semaines, "
 "il est resté silencieux. Les autres pensaient qu'il ne comprenait rien. Puis un jour, "
 "au foot, il a marqué un but et crié : « Oui ! » Toute la classe a ri. À partir de là, "
 "il a commencé à parler.",
 "silencieux : qui ne parle pas",
 [E("Quand l'élève est-il arrivé ?", ""), E("Pourquoi restait-il silencieux ? (à déduire)", ""),
  E("Que s'est-il passé au foot ?", ""), E("Que nous apprend ce texte sur le silence ?", "")],
 "Explique en trois phrases comment aider un nouvel élève.", ["1. En cours d'année.", "2. Il ne parlait pas français.",
  "3. Il a marqué un but et crié de joie.", "4. Que le silence ne veut pas dire l'ignorance.",
  "DÉFI. Vérifier la cohérence."])

c("CM1","Le langage des mains",
 "Dans la classe, deux élèves parlent avec les mains. Ils ne font aucun bruit, mais ils se "
 "comprennent parfaitement. La maîtresse a appris quelques signes pour leur parler. "
 "Un jour, un troisième élève a demandé à apprendre aussi. Puis un quatrième. "
 "À la fin de l'année, toute la classe connaissait vingt signes.",
 "des signes : gestes qui remplacent les mots",
 [E("Comment communiquent les deux élèves ?", ""), E("Que fait la maîtresse ?", ""),
  E("Pourquoi les autres veulent-ils apprendre ? (à déduire)", ""), E("Que penses-tu de cette classe ?", "")],
 "Apprends un signe et explique-le à quelqu'un.", ["1. Avec les mains, en signes.", "2. Elle apprend quelques signes.",
  "3. Par curiosité ou pour pouvoir communiquer avec eux.", "4. Réponse libre.",
  "DÉFI. Vérifier la cohérence."])

c("CM1","La forêt",
 "La forêt derrière le village a toujours été là. Les anciens y ramassaient du bois, "
 "mais rarement. Puis des camions sont venus. Ils ont coupé, encore coupé. Un matin, "
 "les femmes ont dû marcher plus loin pour trouver du bois. Alors le chef a réuni les "
 "habitants. Ils ont planté des arbres jeunes. Il faudra vingt ans.",
 "ramasser : prendre · un habitant : personne qui vit là",
 [E("Que faisaient les anciens dans la forêt ?", ""), E("Qui a coupé les arbres ?", ""),
  E("Pourquoi le chef réunit-il les habitants ? (à déduire)", ""), E("Pourquoi faut-il vingt ans ?", "")],
 "Explique en cinq phrases pourquoi il faut replanter les arbres.", ["1. Ils ramassaient du bois.",
  "2. Des camions.", "3. Parce que la forêt a disparu et qu'il faut la reconstruire.",
  "4. Parce que les arbres grandissent lentement.", "DÉFI. Vérifier la chaîne de conséquences."])

c("CM1","Le repas de famille",
 "Pour l'Aïd, toute la famille se réunit. On tue le zébu, on prépare le riz et les légumes. "
 "Les hommes s'occupent du feu, les femmes de la cuisine, les enfants courent partout. "
 "La grand-mère reste assise, elle donne les ordres. À midi, tout le monde mange ensemble, "
 "même ceux qui se disputaient la semaine passée.",
 "le zébu : animal de la famille des bovins",
 [E("Quelle fête est-ce ?", ""), E("Que fait la grand-mère ?", ""),
  E("Pourquoi tout le monde mange-t-il ensemble ? (à déduire)", ""), E("Quelle fête réunit ta famille ?", "")],
 "Raconte en cinq phrases une fête de ta famille.", ["1. L'Aïd.", "2. Elle reste assise et donne les ordres.",
  "3. Parce que c'est un jour de réunion et de réconciliation.", "4. Réponse libre.",
  "DÉFI. Vérifier la structure narrative."])

# ══════ CM2 (+5) ══════
c("CM2","L'argent de poche",
 "Karim reçoit 10 € par mois. Il voulait une paire de chaussures qui en coûte 55. "
 "Il a acheté des bonbons pendant deux mois. Puis il a décidé de ne plus toucher à son argent. "
 "Il lui a fallu huit mois. Le jour de l'achat, il n'était pas heureux comme il l'imaginait : "
 "il pensait aux bonbons qu'il n'avait pas mangés.",
 "s'abstenir : renoncer à quelque chose volontairement",
 [E("Combien reçoit Karim par mois ?", ""), E("Combien coûtent les chaussures ?", ""),
  E("Pourquoi n'est-il pas heureux à la fin ? (à déduire)", ""), E("Qu'aurais-tu fait à sa place ?", "")],
 "Explique en cinq phrases ce que ce texte dit de l'argent.", ["1. 10 €.", "2. 55 €.",
  "3. Parce qu'il regrette ce qu'il n'a pas fait pendant huit mois : il a oublié le plaisir du projet.",
  "4. Réponse libre, argumentée.", "DÉFI. Vérifier la présence d'un argument et d'un exemple."])

c("CM2","La radio du village",
 "Chaque dimanche, une radio locale diffuse les nouvelles du village. Les gens l'écoutent "
 "en groupe, chez celui qui a l'électricité. On y annonce les naissances, les mariages, "
 "les décès. Mais aussi les décisions du conseil : une nouvelle école, un point d'eau. "
 "Un jour, un jeune a demandé à parler des déchets. Personne n'a ri. Il a eu dix minutes.",
 "diffuser : émettre · un point d'eau : installation pour l'eau",
 [E("Quand la radio diffuse-t-elle ?", ""), E("Que peut-on y annoncer ?", ""),
  E("Pourquoi son intervention est-elle importante ? (à déduire)", ""), E("Que faudrait-il annoncer dans ta commune ?", "")],
 "Écris le contenu d'une émission de radio pour ton village.", ["1. Le dimanche.", "2. Naissances, mariages, décès, décisions du conseil.",
  "3. Parce qu'un jeune peut s'exprimer sur un sujet public, et être écouté.",
  "4. Réponse libre.", "DÉFI. Vérifier la pertinence éditoriale."])

c("CM2","Le sport et l'école",
 "Certains pensent que le sport fait perdre du temps. D'autres affirment qu'il aide à apprendre. "
 "Une étude a suivi deux classes pendant un an : celle qui faisait trente minutes de sport "
 "supplémentaires a obtenu de meilleurs résultats. Les chercheurs expliquent que le mouvement "
 "améliore la concentration et le sommeil. Rien ne prouve, en revanche, que le sport seul "
 "suffise à faire réussir.",
 "une étude : recherche scientifique",
 [E("Quel est le sujet du texte ?", ""), E("Que montrent les résultats de l'étude ?", ""),
  E("Pourquoi les chercheurs nuancent-ils ? (à déduire)", ""), E("Que penses-tu de cette question ?", "")],
 "Écris trois arguments pour défendre le sport à l'école.", ["1. Le lien entre sport et résultats scolaires.",
  "2. La classe avec plus de sport a eu de meilleurs résultats.", "3. Parce que le sport aide mais ne suffit pas.",
  "4. Réponse libre.", "DÉFI. Vérifier la structure argumentative."])

c("CM2","La mémoire de l'île",
 "La grand-mère raconte l'époque où il n'y avait ni route ni hôpital. Elle parle des pirogues, "
 "des nuits sans électricité, du premier dispensaire. Les enfants l'écoutent, incrédules. "
 "« Ce n'était pas il y a si longtemps », dit-elle. Puis elle ajoute : « Un jour, vous raconterez "
 "ce que vous avez vu, et personne ne vous croira non plus. »",
 "un dispensaire : petit centre de soins · incrédule : qui ne peut pas croire",
 [E("Que raconte la grand-mère ?", ""), E("Comment réagissent les enfants ?", ""),
  E("Que signifie la dernière phrase ? (à déduire)", ""), E("Pourquoi faut-il transmettre la mémoire ?", "")],
 "Écris cinq phrases sur un souvenir raconté par un ancien.", ["1. L'époque sans route, sans hôpital, avec les pirogues.",
  "2. Ils sont incrédules.", "3. Que chaque génération sera témoin de changements aussi étonnants.",
  "4. Réponse libre, argumentée.", "DÉFI. Vérifier la cohérence du récit."])

c("CM2","Le choix du collège",
 "À la fin du CM2, il faut choisir un collège. La famille de Nadjati habite loin. "
 "Le collège le plus proche est à quarante minutes de barge. L'autre est à l'internat, "
 "plus réputé, mais elle ne rentrerait que le week-end. Son père dit : « On verra. » "
 "Nadjati, elle, a déjà regardé les horaires et calculé ses heures de sommeil.",
 "un internat : établissement où l'on dort",
 [E("Quel choix doit faire Nadjati ?", ""), E("Quels sont les deux avantages et inconvénients ?", ""),
  E("Pourquoi le père répond-il « on verra » ? (à déduire)", ""), E("Qu'aurais-tu choisi ? Pourquoi ?", "")],
 "Écris la liste des arguments pour chaque collège.", ["1. Choisir entre deux collèges.",
  "2. Proche mais long en barge / internat réputé mais éloigné de la famille.",
  "3. Parce qu'il hésite, ou qu'il ne veut pas décider seul.",
  "4. Réponse libre, argumentée.", "DÉFI. Vérifier l'équilibre des arguments."])
