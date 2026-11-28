# -*- coding: utf-8 -*-
"""Fiches « Compréhension » — textes courts + questions graduées."""

F9 = []
def f(niveau, titre, texte, vocab, memo, exos, defi, corrige):
    F9.append({"id": "c%d" % (len(F9)+1), "niveau": niveau, "matiere": "Compréhension",
               "domaine": "Lecture", "titre": titre, "texte": texte, "vocab": vocab,
               "memo": memo, "exos": exos, "defi": defi, "corrige": corrige})
E = lambda c, *items: {"c": c, "items": list(items)}
Q = ("Réponds par une phrase complète : ① une réponse écrite dans le texte, "
     "② une réponse à déduire, ③ ton avis.")

# ═══════════ CE1 ═══════════
f("CE1","Le retour de l'école",
 "Samira rentre de l'école. Elle pose son cartable près de la porte. Sa mère l'appelle : "
 "« Va chercher de l'eau à la fontaine ! » Samira prend un bidon rouge. Dehors, le soleil est très fort. "
 "Quand elle revient, sa robe est mouillée et elle rit.",
 "un bidon : grand récipient pour transporter de l'eau · une fontaine : endroit où l'eau coule",
 ["La réponse est parfois écrite dans le texte. Parfois, il faut la deviner.",
  "Cherche les indices : les mots qui donnent des informations.",
  "Réponds toujours par une phrase complète."],
 [E("Qui rentre de l'école ?", ""),
  E("Que demande la mère de Samira ?", ""),
  E("Pourquoi sa robe est-elle mouillée ? (réponse à déduire)", ""),
  E("Pourquoi Samira rit-elle ? (à déduire)", ""),
  E("Et toi, aimes-tu aller chercher de l'eau ? Pourquoi ?", "")],
 "Raconte avec tes mots ce que fait Samira, en trois phrases.",
 ["1. C'est Samira qui rentre de l'école.", "2. Elle lui demande d'aller chercher de l'eau à la fontaine.",
  "3. Parce qu'elle a porté le bidon et que l'eau a débordé (ou à cause de la chaleur).",
  "4. Parce qu'elle est contente, ou parce que la situation est amusante.",
  "5. Réponse libre, avec une justification.",
  "DÉFI. Vérifier que l'élève reformule sans recopier."])

f("CE1","Le crabe et l'enfant",
 "Sur la plage de N'Gouja, Yanis ramasse des coquillages. Soudain, il voit un crabe qui marche de travers. "
 "Yanis veut l'attraper, mais le crabe se cache sous un rocher. Yanis attend. Le crabe ressort, "
 "puis file vers la mer. Yanis rit et le laisse partir.",
 "de travers : pas droit · se cacher : se mettre à l'abri",
 ["Un texte raconte souvent une petite histoire : un début, un problème, une fin.",
  "Repère les personnages et le lieu avant de répondre.",
  "Les mots « soudain », « puis », « enfin » indiquent l'ordre."],
 [E("Où se passe l'histoire ?", ""),
  E("Que fait Yanis au début ?", ""),
  E("Pourquoi le crabe se cache-t-il ? (à déduire)", ""),
  E("Que fait le crabe à la fin ?", ""),
  E("Et toi, aurais-tu attrapé le crabe ? Pourquoi ?", "")],
 "Imagine la suite : que fait Yanis après le départ du crabe ?",
 ["1. Sur la plage de N'Gouja.", "2. Il ramasse des coquillages.",
  "3. Parce qu'il a peur d'être attrapé.", "4. Il file vers la mer et s'échappe.",
  "5. Réponse libre et justifiée.", "DÉFI. Réponse libre, cohérente avec l'histoire."])

# ═══════════ CE2 ═══════════
f("CE2","La barge de 7 heures",
 "Chaque matin, Ahamada prend la barge pour aller à Mamoudzou. Il part de Petite-Terre à 7 heures. "
 "Sur le pont, il regarde l'eau. Un jour, il voit un banc de poissons qui saute. "
 "Les autres passagers se penchent aussi. Personne ne parle. Quand la barge arrive, "
 "Ahamada descend le premier, un peu déçu que le trajet soit déjà fini.",
 "une barge : bateau qui transporte passagers et véhicules · un banc de poissons : un groupe de poissons · se pencher : incliner le corps",
 ["Un texte peut raconter une habitude, puis un événement qui change.",
  "Cherche ce qui est habituel et ce qui est exceptionnel.",
  "Les sentiments se devinent : « déçu », « content », « inquiet » ne sont pas toujours écrits."],
 [E("Quel transport Ahamada prend-il ?", ""),
  E("À quelle heure part-il ?", ""),
  E("Qu'est-ce qui est exceptionnel ce jour-là ?", ""),
  E("Pourquoi Ahamada est-il déçu à l'arrivée ? (à déduire)", ""),
  E("Et toi, préfères-tu le bateau ou le bus ? Explique.", "")],
 "Décris en trois phrases ce qu'Ahamada voit depuis le pont.",
 ["1. La barge.", "2. À 7 heures.", "3. Il voit un banc de poissons qui saute.",
  "4. Parce qu'il a tellement aimé le spectacle qu'il aurait voulu que le trajet dure plus longtemps.",
  "5. Réponse libre, avec un argument.",
  "DÉFI. Vérifier que les trois phrases décrivent bien la scène."])

f("CE2","Le cyclone",
 "La veille, la radio a annoncé un cyclone. Papa a cloué des planches sur les fenêtres. "
 "Maman a rempli des bidons d'eau et préparé des bougies. Nous avons rangé les objets du jardin. "
 "La nuit est venue, très noire. Le vent a hurlé pendant des heures. "
 "Au matin, tout était calme. Dehors, un arbre était tombé, mais la maison tenait bon.",
 "clouer : fixer avec des clous · un bidon : récipient pour l'eau · tenir bon : résister",
 ["Un récit suit un ordre : avant, pendant, après.",
  "Repère les mots de temps : « la veille », « la nuit », « au matin ».",
  "Les actions de préparation montrent que la famille a peur, sans le dire."],
 [E("Qui a annoncé le cyclone ?", ""),
  E("Cite trois préparatifs faits par la famille.", ""),
  E("Pourquoi papa cloue-t-il des planches ? (à déduire)", ""),
  E("Comment se sent la famille ? Relève un indice.", ""),
  E("Que ferais-tu, toi, pour préparer ta maison ?", "")],
 "Écris trois phrases pour raconter ce que tu vois au matin, après le cyclone.",
 ["1. La radio.", "2. Clouer les fenêtres, remplir les bidons, préparer les bougies.",
  "3. Pour protéger les fenêtres du vent et des objets projetés.",
  "4. Ils ont peur : « la nuit est venue, très noire » montre l'inquiétude.",
  "5. Réponse libre.", "DÉFI. Vérifier la cohérence avec le texte."])

# ═══════════ CM1 ═══════════
f("CM1","Le marché de Mamoudzou",
 "Dès six heures, le marché couvert de Mamoudzou s'éveille. Les vendeuses disposent leurs légumes en tas "
 "colorés. Une odeur de poisson frais et d'épices se mêle à celle de l'humidité. "
 "Les clients arrivent, hésitent, marchandent. Une vieille femme explique à une jeune fille comment choisir "
 "un bon jacquier : « Regarde la couleur, touche l'écorce, écoute le bruit. » "
 "La jeune fille hoche la tête, mais elle n'a pas tout compris. Elle achète quand même, et la vieille femme sourit.",
 "marchander : discuter le prix · un jacquier : arbre qui donne un gros fruit · l'écorce : la peau du fruit ou de l'arbre",
 ["Un texte descriptif donne des sensations : odeurs, couleurs, bruits.",
  "Les paroles sont entre guillemets.",
  "Un personnage peut ne pas comprendre : le texte le dit parfois à mots couverts."],
 [E("À quelle heure le marché s'éveille-t-il ?", ""),
  E("Cite deux sensations décrites dans le texte.", ""),
  E("Que conseille la vieille femme ?", ""),
  E("Pourquoi la vieille femme sourit-elle à la fin ? (à déduire)", ""),
  E("Trouves-tu ce marché accueillant ? Justifie avec un élément du texte.", "")],
 "Décris en cinq phrases un marché que tu connais, en utilisant au moins trois sensations.",
 ["1. Dès six heures.", "2. L'odeur du poisson et des épices, les tas colorés (ou l'humidité).",
  "3. Regarder la couleur, toucher l'écorce, écouter le bruit.",
  "4. Parce que la jeune fille achète sans avoir tout compris, et cela l'amuse ou la touche.",
  "5. Réponse libre, appuyée sur le texte.",
  "DÉFI. Vérifier la présence de trois sensations différentes."])

f("CM1","Le puits et la sécheresse",
 "Cette année-là, la pluie ne vint pas. Les femmes descendaient au puits de plus en plus tard, "
 "car il fallait attendre que l'eau remonte. Les enfants portaient des seaux trop lourds pour eux. "
 "Un jour, le chef du village réunit tout le monde sous le manguier. Il proposa de creuser un second puits. "
 "Certains se moquèrent : « Nous n'avons pas les moyens ! » Mais les jeunes se levèrent. "
 "Trois mois plus tard, l'eau jaillit. Personne ne se moqua plus.",
 "un puits : trou creusé pour trouver de l'eau · jaillir : sortir avec force · se moquer : rire de quelqu'un",
 ["Un récit raconte souvent un problème, puis une solution.",
  "Repère qui s'oppose à qui : c'est le nœud de l'histoire.",
  "La dernière phrase donne souvent le sens du texte."],
 [E("Pourquoi les femmes attendent-elles au puits ?", ""),
  E("Qui réunit le village et pourquoi ?", ""),
  E("Pourquoi certains se moquent-ils ? (à déduire)", ""),
  E("Que signifie la dernière phrase ? (à déduire)", ""),
  E("Selon toi, qu'est-ce qui fait la force de ce village ?", "")],
 "Raconte cette histoire en cinq phrases, avec tes propres mots.",
 ["1. Parce que l'eau met du temps à remonter : le puits est presque à sec.",
  "2. Le chef du village, pour proposer de creuser un second puits.",
  "3. Parce qu'ils pensent que le village n'a pas assez d'argent.",
  "4. Que la réussite a fait taire les critiques.",
  "5. Réponse libre : la solidarité, le courage des jeunes.",
  "DÉFI. Vérifier que le reformulation conserve le sens."])

# ═══════════ CM2 ═══════════
f("CM2","La mangrove",
 "Entre la terre et le lagon s'étend la mangrove. Ses racines, dressées comme des échasses, "
 "plongent dans une eau tiède et trouble. On y entend le clapotis, le craquement des crabes, "
 "et parfois le cri d'un oiseau. Les pêcheurs y trouvent des crabes et des crevettes. "
 "Mais la mangrove a un autre rôle, moins visible : elle retient la terre arrachée par les pluies "
 "et protège le corail. Beaucoup l'ignorent. Certains y jettent encore leurs déchets, "
 "sans comprendre qu'ils détruisent ce qui les protège.",
 "la mangrove : forêt d'arbres poussant dans l'eau salée · des échasses : longues pattes · le clapotis : bruit léger de l'eau",
 ["Un texte peut décrire puis expliquer.",
  "Les connecteurs « mais », « cependant », « pourtant » introduisent une idée importante.",
  "L'auteur peut donner son point de vue sans le dire directement."],
 [E("Où se trouve la mangrove ?", ""),
  E("Cite deux animaux qu'on y trouve.", ""),
  E("Quel est le rôle invisible de la mangrove ?", ""),
  E("Pourquoi l'auteur dit-il « ce qui les protège » ? (à déduire)", ""),
  E("Que penses-tu du comportement de ceux qui jettent des déchets ?", "")],
 "Explique en cinq phrases pourquoi la mangrove est indispensable, en reprenant les informations du texte.",
 ["1. Entre la terre et le lagon.", "2. Des crabes et des crevettes (ou des oiseaux).",
  "3. Elle retient la terre arrachée par les pluies et protège le corail.",
  "4. Parce que la mangrove protège le corail, qui protège à son tour la côte et les pêcheurs.",
  "5. Réponse libre, argumentée.",
  "DÉFI. Vérifier la reprise des informations et l'ajout d'une explication personnelle."])

f("CM2","Le choix de Mounira",
 "Mounira a seize ans. Sa tante lui propose de venir travailler dans sa boutique à Mamoudzou. "
 "L'argent serait immédiat, et la famille en a besoin. Mais Mounira pense à son baccalauréat, "
 "préparé pendant trois ans. Elle en parle à sa mère, qui ne dit rien pendant longtemps. "
 "Puis elle répond : « Ta grand-mère ne savait ni lire ni écrire. Moi, j'ai appris tard. "
 "Toi, tu peux choisir. » Mounira retourne à ses livres. Le soir, elle range sa chambre "
 "et retrouve ses cahiers de première. Elle sourit.",
 "immédiat : tout de suite · le baccalauréat : examen de fin de lycée · ranger : mettre en ordre",
 ["Un texte peut raconter un dilemme : deux choix possibles.",
  "Repère les arguments de chaque côté.",
  "Un personnage peut changer d'avis : cherche le moment du basculement."],
 [E("Quel âge a Mounira ?", ""),
  E("Que lui propose sa tante ?", ""),
  E("Pourquoi hésite-t-elle ? (à déduire)", ""),
  E("Que signifie la phrase de la mère ? (à déduire)", ""),
  E("Et toi, qu'aurais-tu choisi ? Explique en trois phrases.", "")],
 "Écris la lettre que Mounira pourrait envoyer à sa tante pour expliquer son choix.",
 ["1. Seize ans.", "2. De travailler dans sa boutique, avec un salaire immédiat.",
  "3. Parce que sa famille a besoin d'argent, mais elle veut obtenir son bac.",
  "4. Que l'école est une chance qu'elle doit saisir, parce que les générations précédentes n'ont pas pu.",
  "5. Réponse libre, argumentée.",
  "DÉFI. Vérifier que la lettre donne un argument et reste polie."])
