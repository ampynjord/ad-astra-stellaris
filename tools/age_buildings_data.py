# -*- coding: utf-8 -*-
"""Ad Astra 1.2 - table des 11 batiments d'epoque.

Chaque batiment est debloque par une techno d'epoque (voir age_techs_data.py) et
ne se construit que pendant le confinement. Une fois l'Ascension achevee, les
batiments deja construits restent : seule la construction de nouveaux se ferme.

ATTENTION : le schema exact des batiments a change avec la 4.0 (zones, districts).
Le gabarit vit dans gen_age_buildings.py, a un seul endroit : si un champ est
refuse par le jeu, il se corrige la et se repercute sur les 11 batiments.
"""

# Zones dans lesquelles chaque batiment peut etre eleve. Un batiment ne doit
# jamais contourner la specialisation du district via `urban_automation` : ce
# set est present dans presque toutes les zones et rendait toute construction
# possible partout. Les batiments scientifiques vont dans les zones de
# recherche, les civiques dans les zones d'unite, les militaires en defense,
# et les ateliers dans leur branche industrielle.
#
# `adastra_food_storage` est volontairement un set propre au mod. La zone
# urbaine generique accepte les sets non exclus, alors que les zones
# specialisees n'acceptent que leur liste explicite : greniers et moulins se
# placent donc dans les quartiers urbains sans envahir les autres domaines.
SETS = {
    'building_adastra_cave': 'unity',
    'building_adastra_granary': 'adastra_food_storage',
    'building_adastra_foundry': 'industrial foundry',
    'building_adastra_tablet_house': 'research',
    'building_adastra_courthouse': 'unity',
    'building_adastra_mill': 'adastra_food_storage',
    'building_adastra_citadel': 'fortress',
    'building_adastra_university': 'research',
    'building_adastra_manufactory': 'industrial factory',
    'building_adastra_radio': 'unity',
    'building_adastra_school': 'research',
}

# Emploi cree par chaque batiment : la production vient de gens qui travaillent,
# pas d'un pourcentage abstrait. Scripts d'emplois du jeu de base, qui gerent
# deja les variantes gestalt et empire dechu.
# ATTENTION : le nom est celui du fichier dans common/inline_scripts/jobs/ du
# jeu de base, SANS prefixe. La 1.2 a ete publiee en interne avec
# « building_farmers_add » au lieu de « farmers_add » : le moteur ecrivait
# « Unknown inline_script » au chargement et les batiments d'epoque ne
# creaient AUCUN emploi. Rien ne le montrait en jeu, le batiment se
# construisait normalement.
JOBS = {
    'building_adastra_cave': 'unity_jobs_add',
    'building_adastra_granary': 'farmers_add',
    'building_adastra_foundry': 'miners_add',
    'building_adastra_tablet_house': 'researchers_add',
    'building_adastra_courthouse': 'enforcers_add',
    'building_adastra_mill': 'farmers_add',
    'building_adastra_citadel': 'soldiers_add',
    'building_adastra_university': 'researchers_add',
    'building_adastra_manufactory': 'factory_add',
    'building_adastra_radio': 'entertainers_add',
    'building_adastra_school': 'researchers_add',
}

# Nombre d'emplois par age, en variables du jeu de base.
AGE_JOBS = {
    "stone": "@building_static_jobs_low_3", "bronze": "@building_static_jobs_low_3",
    "iron": "@building_static_jobs_3", "medieval": "@building_static_jobs_3",
    "steam": "@building_static_jobs_low", "machine": "@building_static_jobs_low",
}

# La capitale d'epoque : posee au demarrage, pas construite par le joueur, donc
# hors de la liste BUILDINGS - mais sa localisation doit vivre au meme endroit.
# La chaine des capitales d'epoque. Posee au demarrage, jamais construite : le
# joueur l'AMELIORE d'un age a l'autre, et le dernier palier debouche sur
# l'Administration planetaire du jeu de base, qui reprend ensuite sa propre
# chaine (Centre administratif, Capitale systeme). Le siege du pouvoir suit donc
# la civilisation du cercle de pierres jusqu'aux ministeres.
#
# La techno prerequise d'un palier appartient a l'age PRECEDENT, jamais au sien.
# Deux raisons. D'abord un depart tardif : la capitale de l'age de depart doit
# etre posable le premier jour, or les technos de l'age de depart ne sont pas
# offertes - seules celles des ages deja traverses le sont. Ensuite le rythme :
# l'amelioration devient disponible vers la fin de l'age en cours, juste avant
# d'entrer dans le suivant, ce qui est exactement le moment ou le siege du
# pouvoir change de forme.
#
# Champs : cle, techno prerequise (None = pose au demarrage), age, nom FR/EN,
# description FR/EN, logement, agrements, emplois de colon, emplois de gardien,
# et champs optionnels zh/dzh pour le chinois simplifie (non bloquant si absent).
# Les emplois sont en centiemes, convention du jeu de base : 100 = un emploi.
CAPITAL_CHAIN = [
    dict(key="building_adastra_seat", icon="building_adastra_seat", age="stone", tech=None,
         fr="Cercle de pierres", en="Ring of Stones", zh="议事石环",
         dfr="Pas un batiment : un endroit. On s'y assoit en rond parce que personne n'accepte d'etre derriere un autre.",
         den="Not a building: a place. People sit in a ring because nobody accepts standing behind anyone else.",
         dzh="这还算不上建筑，只是一处场所。人们围坐成环，只因谁也不愿站在他人身后。",
         housing=200, amenities=300, colonists=100, enforcers=0, cost=50),
    dict(key="building_adastra_seat_bronze", icon="building_adastra_seat_bronze", age="bronze", tech="tech_adastra_language",
         fr="Maison commune", en="Common House", zh="公共会堂",
         dfr="Un toit assez grand pour contenir tout le monde en cas d'orage, et assez central pour qu'on sache ou aller quand ca ne va pas.",
         den="A roof big enough to hold everyone in a storm, and central enough that people know where to go when things go wrong.",
         dzh="这片足够宽大的屋顶能在风暴来临时容下所有人，居中的位置也让人们在遭遇变故时知道该往哪里去。",
         housing=300, amenities=400, colonists=100, enforcers=0, cost=75),
    dict(key="building_adastra_seat_iron", icon="building_adastra_seat_iron", age="iron", tech="tech_adastra_first_city",
         fr="Palais", en="Palace", zh="王宫",
         dfr="Le pouvoir cesse de se deplacer et se met a habiter quelque part. C'est plus commode, et beaucoup plus dangereux.",
         den="Power stops travelling and starts living somewhere. That is more convenient, and far more dangerous.",
         dzh="权力不再四处迁徙，而是有了固定的居所。这样做固然便利得多，却也危险得多。",
         housing=400, amenities=500, colonists=100, enforcers=100, cost=110),
    dict(key="building_adastra_seat_medieval", icon="building_adastra_seat_medieval", age="medieval", tech="tech_adastra_law",
         fr="Cour et chancellerie", en="Court and Chancery", zh="王庭与文书署",
         dfr="Une salle pour trancher, une piece a cote pour ecrire ce qui a ete tranche. La seconde finira par compter davantage que la premiere.",
         den="A hall for ruling, a room next door for writing down what was ruled. The second will end up mattering more than the first.",
         dzh="一间大厅用于施政裁断，隔壁的房间负责将裁断记录在案。后者最终会比前者更为重要。",
         housing=500, amenities=600, colonists=200, enforcers=100, cost=150),
    dict(key="building_adastra_seat_renaissance", icon="building_adastra_seat_renaissance", age="renaissance", tech="tech_adastra_stone_architecture",
         fr="Hotel de ville", en="Town Hall", zh="市政厅",
         dfr="La ville se paie un batiment a elle, avec une horloge dessus. Elle annonce que le temps de tous vaut la peine d'etre affiche.",
         den="The city buys itself a building, with a clock on top. It announces that everyone's time is worth displaying.",
         dzh="城市为自己购置了一座屋顶装有钟表的建筑，宣告着每个人的时间都值得公开展示。",
         housing=600, amenities=700, colonists=200, enforcers=200, cost=200),
    dict(key="building_adastra_seat_steam", icon="building_adastra_seat_steam", age="steam", tech="tech_adastra_printing",
         fr="Palais du gouvernement", en="Government House", zh="政府大楼",
         dfr="On y compte les habitants, on y leve l'impot, on y decide du trace des voies ferrees. L'Etat commence a savoir ce qu'il contient.",
         den="Here the inhabitants are counted, the taxes levied, the railway lines drawn. The state begins to know what it contains.",
         dzh="统计人口、征收赋税与规划铁路线都在这里进行。国家开始清楚自己境内有些什么。",
         housing=750, amenities=800, colonists=300, enforcers=200, cost=260),
    dict(key="building_adastra_seat_industrial", icon="building_adastra_seat_industrial", age="industrial", tech="tech_adastra_steam_engine",
         fr="Ministeres", en="The Ministries", zh="中央部委",
         dfr="Le gouvernement ne tient plus dans une salle : il lui faut des couloirs, des services, des archives. Le dernier siege avant l'administration planetaire.",
         den="Government no longer fits in one hall: it needs corridors, departments, archives. The last seat before planetary administration.",
         dzh="一间大厅已经容不下整个政府，它需要长廊、司局与档案室。这是建立行星管理局前的最后一处权力中枢。",
         housing=900, amenities=900, colonists=300, enforcers=300, cost=330),
]

# Entretien des sept sieges du pouvoir : (energie, minerais, nourriture).
# L'energie s'applique une fois le Reseau electrique connu ; sinon c'est le
# couple minerais/nourriture. Un palais coute a entretenir - on n'a jamais loge
# un gouvernement gratuitement.
CAPITAL_UPKEEP = [
    (1, 1, 1),   # Cercle de pierres
    (1, 1, 1),   # Maison commune
    (2, 2, 1),   # Palais
    (2, 2, 1),   # Cour et chancellerie
    (3, 3, 2),   # Hotel de ville
    (3, 3, 2),   # Palais du gouvernement
    (4, 4, 2),   # Ministeres
]

# Compatibilite : le premier palier reste designe par CAPITAL dans le reste de
# l'outillage.
CAPITAL = CAPITAL_CHAIN[0]

# Entretien d'AVANT l'electricite, en (minerais, nourriture).
#
# Le principe pose le 15/08 : couper la facture energetique ne veut pas dire
# rendre les batiments gratuits. Une civilisation pre-industrielle entretient
# ses ouvrages avec deux choses, et deux seulement - de la matiere qui s'use
# (pierre, bois, chaume, metal) et des bras qu'il faut nourrir. C'est donc en
# minerais et en nourriture que la facture est reecrite, pas en rien du tout.
#
# Le total vaut environ le double de la ligne energetique du meme age. Les
# excedents releves en jeu a l'age de pierre (+26 minerais, +21 nourriture par
# mois) laissent largement la place ; l'objectif est qu'un batiment se sente,
# pas qu'il etrangle.
AGE_UPKEEP_PRE = {
    "stone":    (1, 1),
    "bronze":   (1, 1),
    "iron":     (2, 1),
    "medieval": (2, 1),
    "steam":    (2, 2),
    "machine":  (3, 2),
}

# Cout et duree par age, appliques a tous les batiments de cet age.
AGE_COST = {
    "stone":    (40, 1, 240),
    "bronze":   (60, 1, 300),
    "iron":     (80, 2, 330),
    "medieval": (110, 2, 360),
    "steam":    (150, 3, 420),
    "machine":  (200, 3, 480),
}

ICONS = {'building_adastra_cave': 'building_adastra_cave', 'building_adastra_granary': 'building_adastra_granary', 'building_adastra_foundry': 'building_adastra_foundry', 'building_adastra_tablet_house': 'building_adastra_tablet_house', 'building_adastra_courthouse': 'building_adastra_courthouse', 'building_adastra_mill': 'building_adastra_mill', 'building_adastra_citadel': 'building_adastra_citadel', 'building_adastra_university': 'building_adastra_university', 'building_adastra_manufactory': 'building_adastra_manufactory', 'building_adastra_radio': 'building_adastra_radio', 'building_adastra_school': 'building_adastra_school'}


import re as _re
PROD_MOD = _re.compile(r"planet_jobs_\w+_produces_mult")

# 12/12 : zh/dzh optionnels pour ne pas bloquer la generation si un nouveau batiment n'est pas encore traduit.
B = lambda key, age, tech, cat, fr, en, dfr, den, mods, zh=None, dzh=None: dict(
    key=key, age=age, tech=tech, cat=cat, fr=fr, en=en, dfr=dfr, den=den,
    zh=zh, dzh=dzh,
    mods={k: v for k, v in mods.items() if not PROD_MOD.match(k)},
    icon=ICONS[key], job=JOBS[key], sets=SETS[key])

BUILDINGS = [
 B("building_adastra_cave", "stone", "tech_adastra_cave_art", "unity",
   "Monument des ancêtres", "Ancestral Monument",
   "Une pierre dressée à l'écart du campement, couverte de mains peintes. On y vient depuis quatre générations, et chaque génération ajoute la sienne à côté des autres.",
   "A stone raised apart from the camp, covered in painted hands. Four generations have come here, and each one adds its own beside the others.",
   {"planet_jobs_unity_produces_mult": 0.15, "planet_stability_add": 3},
   zh="先祖纪念碑",
   dzh="营地外立着一块布满彩绘手印的巨石。四代人先后来到这里，每一代都在前人的印记旁添上自己的手印。"),

 B("building_adastra_granary", "bronze", "tech_adastra_agriculture", "resource",
   "Grenier", "Granary",
   "Le premier bâtiment que nous ayons construit pour un moment qui n'est pas encore arrivé. Une civilisation commence quand elle apprend à se méfier de l'hiver.",
   "The first building we ever raised for a moment that has not yet come. A civilisation begins when it learns to distrust the winter.",
   {"planet_jobs_food_produces_mult": 0.15, "planet_stability_add": 3},
   zh="粮仓",
   dzh="这是我们为尚未到来的时日建起的第一座建筑。文明始于学会对寒冬心存戒备。"),

 B("building_adastra_foundry", "bronze", "tech_adastra_bronze", "manufacturing",
   "Fonderie", "Foundry",
   "Le feu y est entretenu jour et nuit. Le fondeur est le seul artisan que personne ne songe à contredire.",
   "The fire is kept alive day and night. The smelter is the one craftsman nobody thinks to argue with.",
   {"planet_jobs_minerals_produces_mult": 0.15},
   zh="铸造工坊",
   dzh="炉火昼夜不熄。在所有工匠里，唯独掌炉的冶匠从来没人想着去同他争辩。"),

 B("building_adastra_tablet_house", "bronze", "tech_adastra_writing", "research",
   "Maison des tablettes", "House of Tablets",
   "On y apprend à tracer les signes, et surtout à les relire. Le premier endroit où le savoir survit à celui qui l'a écrit.",
   "Here one learns to draw the signs, and above all to read them back. The first place where knowledge outlives the one who wrote it.",
   {"planet_jobs_physics_research_produces_mult": 0.15, "planet_jobs_society_research_produces_mult": 0.15, "planet_jobs_engineering_research_produces_mult": 0.15},
   zh="泥板书库",
   dzh="人们在这里学习刻写符号，更重要的是学会把它们重新读出来。这是第一处让知识比书写者留存得更久的地方。"),

 B("building_adastra_courthouse", "iron", "tech_adastra_law", "government",
   "Tribunal", "Courthouse",
   "La loi y est affichée à l'entrée, lisible par quiconque sait lire. Le reste du bâtiment ne sert qu'à tenir cette promesse.",
   "The law is posted at the entrance, legible to anyone who can read. The rest of the building exists only to keep that promise.",
   {"planet_stability_add": 8, "planet_crime_add": -10},
   zh="法院",
   dzh="律法公示在入口处，只要识字就能读懂。整座建筑的其余部分都只为兑现这一承诺而设。"),

 B("building_adastra_mill", "medieval", "tech_adastra_mills", "resource",
   "Moulin", "Mill",
   "Il tourne tant que le vent souffle ou que l'eau descend, sans qu'on lui demande rien. Le premier ouvrier qui ne se plaint jamais - et il moud assez de grain pour nourrir un village entier.",
   "It turns as long as the wind blows or the water falls, asking nothing. The first worker who never complains - and it grinds enough grain to feed a whole village.",
   {"planet_jobs_food_produces_mult": 0.15},
   zh="磨坊",
   dzh="只要有风吹过或有水流落下，它便一无所求地一直转动。这是第一位从不抱怨的劳工，磨出的谷物足以养活整座村庄。"),

 B("building_adastra_citadel", "medieval", "tech_adastra_stone_architecture", "government",
   "Citadelle", "Citadel",
   "Des murs assez épais pour que la population entière puisse y tenir pendant un siège. On espère ne jamais avoir à vérifier.",
   "Walls thick enough to hold the whole population through a siege. One hopes never to have to check.",
   {"planet_housing_add": 5, "planet_stability_add": 5},
   zh="城塞",
   dzh="厚实的城墙足以庇护全体居民熬过一场围困。但愿永远不必验证这一点。"),

 B("building_adastra_university", "medieval", "tech_adastra_scholasticism", "research",
   "Université", "University",
   "Une corporation de maîtres et d'élèves, avec ses propres règles et ses propres querelles. Elle survivra aux royaumes qui l'ont fondée.",
   "A corporation of masters and students, with its own rules and its own feuds. It will outlast the kingdoms that founded it.",
   {"planet_jobs_physics_research_produces_mult": 0.20, "planet_jobs_society_research_produces_mult": 0.20, "planet_jobs_engineering_research_produces_mult": 0.20},
   zh="大学",
   dzh="这是由学者与学生结成的自治团体，有着自己的规章与纷争。它将比创立它的王国存续得更久。"),

 B("building_adastra_manufactory", "steam", "tech_adastra_steam_engine", "manufacturing",
   "Manufacture", "Manufactory",
   "Le bruit s'entend depuis l'autre bout de la ville, et ne s'arrête jamais tout à fait. On y produit en un mois ce qu'un atelier faisait en un an.",
   "The noise carries across the town and never quite stops. A month here makes what a workshop made in a year.",
   {"planet_jobs_consumer_goods_produces_mult": 0.20},
   zh="制造工场",
   dzh="轰鸣声传遍整座城镇，几乎从未停歇。这里一个月的产量就抵得上过去作坊一整年的产出。"),

 B("building_adastra_radio", "machine", "tech_adastra_radio", "unity",
   "Station de radiodiffusion", "Broadcasting Station",
   "Un mât, un studio, et soudain la même voix dans chaque cuisine du pays. Personne n'a encore mesuré ce que cela va changer.",
   "A mast, a studio, and suddenly the same voice in every kitchen in the country. Nobody has yet measured what that will change.",
   {"planet_jobs_unity_produces_mult": 0.20, "planet_amenities_add": 5},
   zh="广播电台",
   dzh="一座发射塔配上一间播音室，转眼就让全国每一间厨房里都响起了同一个声音。还没有人估量过这将会带来怎样的改变。"),

 B("building_adastra_school", "machine", "tech_adastra_mass_education", "research",
   "École publique", "Public School",
   "Gratuite, obligatoire, et vivement contestée. Dans deux générations, plus personne ne se souviendra qu'elle a dû être imposée.",
   "Free, compulsory and fiercely contested. In two generations nobody will remember that it had to be imposed.",
   {"planet_jobs_physics_research_produces_mult": 0.15, "planet_jobs_society_research_produces_mult": 0.15, "planet_jobs_engineering_research_produces_mult": 0.15, "logistic_growth_mult": 0.10},
   zh="公立学校",
   dzh="免费的义务教育在推行时伴随着激烈的争论。再过两代人就不会有人记得它当初是靠强制推行的。"),
]
