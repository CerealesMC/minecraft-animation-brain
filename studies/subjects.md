# Models, materials and staging

[All boards](README.md)

Start with the observation. Treat the modeling, staging and timing suggestions as proposals for a new scene. The notes are in French.

[PNJ et figurants](#pnj) · [Gros plan et réaction](#visage) · [Peinture, surcouche ou accessoire](#tenue) · [Objet tenu et item de jeu](#objets) · [Élytres et équipement porté](#elytres) · [Créature, dino et appuis](#dino) · [Décor jouable et échelle](#decor) · [Pixels, UV et cohérence](#texture) · [Eau, crue et contact](#eau) · [Lumière sur un visage plat](#lumiere) · [Drapeau et tissu en mouvement](#tissu) · [Mouvements collectifs](#collectif) · [Caméra, focale et suivi](#camera) · [Blocs, modules et façades](#blocs)

## pnj

**PNJ et figurants** · [L3](boards-30.md#l3) · [S4](boards-27.md#s4) · [T15](boards-04.md#t15) · [J1](boards-21.md#j1)

Dans L3, le motif des chemises et le décalage des têtes différencient les rangs. Dans Le Raccourci, les manches et les ailes restent visibles sous le pont avec les yeux peints.

**Modèle** · Démarrer avec un skin original 64 × 64 sur Ice Cube. Choisir le bon gabarit de bras, vérifier le devant et le dos. Pour un figurant lointain, peindre les yeux sur la texture et laisser les doigts groupés. Utiliser une seconde couche pour la coiffure si le contour le demande.

**Espace** · Poser trois groupes dans la rue en laissant le passage du héros libre. Alterner hauteurs par les marches et distances par les paliers. Détacher les têtes du mur par sa valeur.

**Mouvement** · Orienter la tête et le buste vers une cible. Répartir les rôles, celui qui voit, celui qui suit, celui qui continue sa tâche. Décaler les prises d’appui d’après le signal reçu.

**Vérification** · Au format de diffusion et à vitesse réelle, identifie-t-on le témoin utile ? Sinon, dégager sa silhouette et modifier son geste avant de complexifier le modèle.

## visage

**Gros plan et réaction** · [M10](boards-02.md#m10) · [W1](boards-32.md#w1) · [Z8](boards-21.md#z8) · [J2](boards-21.md#j2)

Le retournement de M10 et le clignement de W1 transmettent deux informations différentes. Sur Maé, les yeux peints au centre ne visent plus la fusée aussi précisément.

**Modèle** · Charger Ice Cube avant d’ouvrir la scène. Vérifier indépendamment les commandes de visage, d’yeux et de bouche. Tester Eye Tracker, Left Eye Blink, Right Eye Blink et Jaw sur la version installée. Retirer les traits peints qui doublent le visage animé.

**Espace** · Installer une cible à la vraie profondeur de l’objet. Garder le bord du visage devant une valeur distincte et un intervalle entre le menton et la main.

**Mouvement** · Esquisser une intention au repos, une fixation et une réponse du buste. Essayer un clignement pendant le changement de pensée. Éviter de déplacer tous les contrôles sur la même image.

**Vérification** · Comparer avec et sans sourcils. Peut-on montrer précisément ce qu’il regarde ? À la coupe, l’autre personnage est-il toujours du même côté ?

## tenue

**Peinture, surcouche ou accessoire** · [D3](boards-25.md#d3) · [H8](boards-25.md#h8) · [Q2](boards-29.md#q2) · [L1](boards-30.md#l1)

Dans D3, le vêtement est vérifié en flexion. Au seuil du bateau de Q2, le contour de la couronne se lit de dos. La manche de L1 survit au changement de point de vue.

**Modèle** · Peindre les coutures et les couleurs. Essayer Hat Layer ou Body Outer pour une mèche et une veste. Séparer seulement ce qui déborde, pivote ou s’attrape. Sur Maé, les lunettes et les cinq parties du foulard sont des objets indépendants de la texture.

**Espace** · Vérifier l’espace entre le haut de la tête et les cadres de porte. Donner au masque un fond simple si ses couleurs reprennent le décor.

**Mouvement** · Tester le coude plié, la tête baissée et le bras levé. Laisser le vêtement retomber après le corps seulement s’il a de l’amplitude dans ce plan. Préserver la continuité des accessoires entre les prises.

**Vérification** · Pour chaque objet ajouté, montrer le cadre où il modifie le profil ou aide le récit. S’il disparaît dans les pixels, le simplifier sur toute la séquence.

## objets

**Objet tenu et item de jeu** · [S1](boards-25.md#s1) · [W1](boards-32.md#w1) · [D2](boards-25.md#d2) · [L1](boards-30.md#l1)

S1 isole le cube avant l’effet. La lame de W1 passe sous les yeux. Dans la version de Bare Bones examinée, le canevas de l’émeraude fait 16 × 16 et le dessin opaque tient dans 10 × 12.

**Modèle** · Partir de l’item disponible dans le pack autorisé. Utiliser l’import d’item MCprep pour un sprite, ou le modèle JSON quand il existe. Préserver l’alpha, l’échelle du canevas et les UV. Pour un objet inédit, dessiner un motif original sur cette grille.

**Espace** · Tester la tranche sur deux fonds. Garder la main du côté de la poignée. Vérifier l’échelle à côté d’un bloc et d’une paume avant d’ajuster la caméra.

**Mouvement** · Placer l’origine à la prise. Piloter l’objet avec la main pendant l’attache. Au lâcher, garder la transformation monde et poursuivre la vitesse du poignet. Contrôler l’image précédente et la suivante.

**Vérification** · La pointe traverse-t-elle le bras ? La prise tourne-t-elle dans le vide ? En profil, le dessin reste-t-il lisible sans halo ?

## elytres

**Élytres et équipement porté** · [J11](boards-22.md#j11) · [M7](boards-02.md#m7) · [Q2](boards-29.md#q2) · [B13](boards-19.md#b13)

Le toit de J11 donne un point de disparition puis les ailes reviennent en diagonale. La plage de M7 donne la hauteur. Bare Bones contient une icône 16 × 16 et une texture d’équipement 64 × 32 distincte.

**Modèle** · Choisir l’équipement porté et sa texture d’entité adaptée à la version. Vérifier la texture des ailes dans la surcouche active. Prévoir deux pivots de dos et la place du foulard entre eux.

**Espace** · Modéliser le bord de départ, la zone basse et le point de sortie avant les détails. Garder une marge sous le pont sur toute l’envergure. Vérifier au profil et en vue de dessus.

**Mouvement** · Séparer l’impulsion du pied, la perte de hauteur, le déploiement, la prise de vitesse et le redressement. Incliner le bassin avant le virage puis amortir le retour des ailes avec une légère asymétrie.

**Vérification** · À la lecture en silhouette, où commence la portance ? Revoir les extrémités de chaque aile juste avant et après le passage étroit.

## dino

**Créature, dino et appuis** · [G5](boards-30.md#g5) · [G6](boards-27.md#g6) · [G9](boards-32.md#g9) · [G10](boards-32.md#g10) · [Z11](boards-21.md#z11)

Les pieds retrouvent le sol avant que le cou s’immobilise dans G5. G6 montre une queue qui contrebalance le museau. G10 rapproche un animal filmé d’une marche de quadrupède.

**Modèle** · Si un modèle original existe déjà dans le projet, vérifier ses pivots. Sinon, partir d’un profil en grandes masses sous Blockbench, UV cohérents, puis tester l’import d’un modèle Blockbench par Sparkle. Séparer bassin, cage, cou, gueule, chaîne de queue et appuis. Garder les écailles en texture.

**Espace** · Montrer un bloc d’échelle et de vraies ombres de contact. Laisser une bande calme derrière le museau. Prévoir les virages de la queue en vue de dessus avant d’ajouter les arbres.

**Mouvement** · Poser chaque empreinte dans le monde. Faire passer le poids sur la patte porteuse, puis décoller la suivante. Déphaser tête, cage et pointe de queue. Pour la harde, donner un rayon de virage et un temps de réaction à chaque file.

**Vérification** · Superposer trois images du pied chargé. Il doit rester à la même place tant que l’appui ne roule pas. Regarder ensuite les collisions de queue et la récupération après l’arrêt.

## decor

**Décor jouable et échelle** · [V2](boards-24.md#v2) · [V3](boards-26.md#v3) · [G1](boards-30.md#g1) · [F7](boards-01.md#f7) · [Q2](boards-29.md#q2)

Les arches de V2 se retrouvent en plongée. La roche sous l’île de V3 lui donne une assise. F7 lie la taille du casque à celle des tours.

**Modèle** · Choisir un monde ou un schéma original ou fourni. Vérifier la pile de ressources et la version de l’importeur. Pour un nouveau lieu, composer en blocs, escaliers, dalles et barrières du même univers. Utiliser un joueur témoin à la taille de la scène.

**Espace** · Dessiner un chemin jouable, un seuil marquant et une destination. Séparer ce qui passe devant l’objectif, ce que les acteurs peuvent toucher et le fond. Créer des variations utiles, un accès, une parcelle, une trace d’usage. Cadrer la façade et le dessous du pont.

**Mouvement** · Filmer une marche continue du départ à l’arrivée avant le découpage. Tester la hauteur de tête et les dégagements. Éclairer d’abord le sol utile et l’entrée, puis contrôler les silhouettes en contre-jour.

**Vérification** · En masquant les décorations, peut-on suivre le trajet, reconnaître la destination et expliquer l’échelle ? Vérifier toute la largeur du cadre pendant le travelling.

## texture

**Pixels, UV et cohérence** · [L1](boards-30.md#l1) · [D3](boards-25.md#d3) · [B6](boards-19.md#b6)

Les deux skins originaux de la scène sont en 64 × 64 avec interpolation Closest. Les planches et la pierre examinées dans la variante étudiée sont en 16 × 16. D3 montre la texture pendant la flexion.

**Modèle** · Choisir une densité par famille de modèles. Déplier chaque face sur des pixels entiers, protéger les bords d’atlas et respecter l’alpha. Vérifier que le bon pack a priorité. Garder les textures colorées en sRGB et les données de masque selon leur usage.

**Espace** · Comparer un bloc de référence au bloc importé. Inspecter les faces tournées, les couches de feuillage et les portes. Éviter les faces coplanaires concurrentes. Contrôler l’échelle de l’objet avant les UV.

**Mouvement** · Rendre quelques images fixes avec l’interpolation au plus proche, puis un passage en diagonale à la résolution cible. En cas de scintillement distant, tester un suréchantillonnage et une réduction propre. Isoler le flou de mouvement pendant le diagnostic.

**Vérification** · Inspecter à 100 % une couture, un œil, une feuille et une surface en fuite. Un pixel qui saute au repos suggère une face superposée ou une animation de matériau à examiner.

## eau

**Eau, crue et contact** · [B1](boards-19.md#b1) · [B3](boards-19.md#b3) · [Y6](boards-18.md#y6) · [Y7](boards-18.md#y7) · [J5](boards-21.md#j5)

La gerbe de B1 se troue en se dispersant. Dans Y7, l’onde naît près de la ligne de pêche. Dans le fichier water\_still du pack examiné, une seule valeur RGBA est présente.

**Modèle** · Partir d’une surface continue découpée par les berges. Séparer niveau principal, front de crue et quelques plaques de mousse. Utiliser des fragments carrés près des impacts et une matière qui reçoit les reflets du lieu.

**Espace** · Marquer trois hauteurs sur une marche, un poteau et un seuil. Donner au reflet un côté sombre et un côté ciel. Réserver le blanc aux crêtes. Prévoir le trajet de l’eau autour des obstacles en vue de dessus.

**Mouvement** · Faire atteindre la marche basse avant le seuil. Dévier le courant au pilier, décaler l’écume en aval, faire réagir l’objet flottant puis le corps du témoin. Garder une rive visible d’une coupe à l’autre.

**Vérification** · Sans particules, peut-on indiquer la direction, le niveau précédent et le prochain lieu touché ? Revoir le contact de la coque et le bord des marches sur plusieurs images.

## lumiere

**Lumière sur un visage plat** · [P1](boards-11.md#p1) · [C17](boards-09.md#c17) · [F3](boards-01.md#f3) · [B6](boards-19.md#b6)

À l’image 7 du Raccourci, déplacer la même source latérale change le côté de la tête qui ressort. L’éclairage global, le skin et la géométrie restent en place. Les notes de Bram Stout sur Minecraft Live 2022 expliquent cette recherche de relief.

**Modèle** · Conserver les faces planes. Rendre le personnage avec son skin prévu. Garder le contrôle de la brillance et vérifier le contour avant d’envisager un biseau ou une surcouche.

**Espace** · Donner une direction au soleil du lieu. Comparer la lumière du décor seule à une source douce proche d’un côté et de l’autre. Regarder la tempe, le front et la séparation avec les cheveux. Éviter de doubler un éclairage existant du pack.

**Mouvement** · Vérifier au début, au milieu et à la fin du pivot. Dans le plan animé, garder le sens d’une fenêtre ou du soleil. Les sources liées au cadre sont un outil de diagnostic sur les poses fixes.

**Vérification** · Est-ce toujours le personnage qui attire l’œil ? La direction et la couleur de la lumière restent-elles cohérentes après le raccord ?

## tissu

**Drapeau et tissu en mouvement** · [D3](boards-25.md#d3) · [S4](boards-27.md#s4) · [H12](boards-25.md#h12)

D3 permet d’observer ce que devient un vêtement dans le pli. Les accents de couleur de H12 identifient un groupe. Le drapeau proposé est un essai pour le projet.

**Modèle** · Commencer par une bannière de la famille de blocs choisie ou un plan texturé original avec une hampe. Garder le dessin entier sur la grille UV et une bordure lisible au revers. Ajouter juste les divisions qui servent à la flexion.

**Espace** · Éloigner le bord libre du toit et ménager un fond calme derrière l’emblème. Garder le point de fixation visible. Vérifier la face arrière du tissu.

**Mouvement** · Fixer le côté de la hampe. Propager une courbe depuis l’attache vers le bord libre. Faire réagir les autres fanions au même vent avec un léger retard selon leur position.

**Vérification** · La hampe glisse-t-elle ? L’emblème reste-t-il continu entre les plis ? Vérifier que les deux faces ne clignotent pas en passant de profil.

## collectif

**Mouvements collectifs** · [R1](boards-20.md#r1) · [S3](boards-27.md#s3) · [S9](boards-29.md#s9) · [Z10](boards-21.md#z10)

La crête de R1, la ligne de gardes de S3 et le ballon de Z10 fournissent des repères que plusieurs personnages partagent. Les réponses diffèrent selon leur position.

**Modèle** · Préparer quelques skins et des poses de rôle, un meneur, un retardataire et un témoin. Réserver les commandes supplémentaires aux interactions lisibles. Pour une harde, tenir compte de la longueur du corps entier.

**Espace** · Tracer les voies au sol et les points de conflit. Protéger un couloir de vue vers le héros. Échelonner les arrivées au goulet en fonction de la place, avec une zone libre après l’obstacle.

**Mouvement** · Animer d’abord le signal puis le premier rang qui le voit. Transmettre les réactions aux suivants selon leur visibilité. Varier départ, longueur du pas et freinage. Contrôler les appuis après les décalages de temps.

**Vérification** · À la première lecture, sait-on qui a lancé le mouvement et qui l’a suivi ? Inspecter un départ, le passage étroit et l’arrêt image par image.

## camera

**Caméra, focale et suivi** · [M7](boards-02.md#m7) · [F7](boards-01.md#f7) · [J11](boards-22.md#j11) · [V2](boards-24.md#v2)

Sur les images 149 à 188 du Raccourci, la caméra fixe perd la pilote à gauche vers 185. La version mobile garde son profil. Le témoin de la vitesse le plus proche est la pile du pont.

**Modèle** · Commencer par la trajectoire du corps avec le volume des ailes en place. Marquer la position des yeux, des pieds et des extrémités des ailes. Garder la caméra indépendante du rig pour tester le mouvement sans correction automatique.

**Espace** · Choisir un montant proche qui puisse traverser l’arrière du cadre et une destination qui se déplace lentement au fond. Si un détail barre les yeux ou tangente l’aile, décaler l’axe avant de le remodeler.

**Mouvement** · Essayer une caméra fixe au point de décision puis une prise qui accompagne le virage. Établir la pose d’arrivée et la focale à la coupe. Vérifier la direction d’écran du premier et du dernier geste, sans amortissement automatique sur chaque image.

**Vérification** · Dans les deux prises, quel élément traverse la plus grande distance à l’écran ? Pour la coupe suivante, faut-il laisser sortir le joueur ou préserver son expression ?

## blocs

**Blocs, modules et façades** · [L6](boards-30.md#l6) · [Q16](boards-31.md#q16) · [V1](boards-24.md#v1) · [G1](boards-30.md#g1)

Dans World Builder, un joueur et une façade partagent la même grille. La tour de More Villages et les niveaux de V1 fournissent un profil commun aux vues éloignées et au passage dans la rue.

**Modèle** · Commencer par une porte franchissable et un pan de mur dans le style du pack disponible. Importer les blocs du projet avec leurs états, sens et textures. Pour les créations originales, dessiner les grands volumes sur la grille et garder les petits motifs dans les pixels.

**Espace** · Préparer un angle, un prolongement et une terminaison. Laisser une logique d’accès aux gouttières, barrières et escaliers. Varier la profondeur des ouvertures, le rythme des poteaux et les matériaux selon l’usage du lieu.

**Mouvement** · Déplacer un témoin du premier au dernier seuil. Regarder la répétition depuis la rue, sous le débord du toit et au prochain angle de caméra. Supprimer tout détail qui crée une tangence au passage du visage.

**Vérification** · À hauteur de joueur, la main peut-elle atteindre la poignée ? Sur la vue large, la façade a-t-elle encore la même structure quand on masque les ornements ?
