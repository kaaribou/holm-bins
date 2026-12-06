# 🗑️ HOLM Poubelles

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/)
![Version](https://img.shields.io/github/v/release/kaaribou/holm-bins)
![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.6%2B-03a9f4)

🇫🇷 Français · [🇬🇧 English](README.en.md)

**Quelle poubelle sortir, et quand ? Les prochaines collectes, un rappel la veille, et une carte animée qui se règle d'un clic, sans capteur modèle ni calendrier à tenir à jour.**

HOLM Poubelles connaît les jours de collecte de chacune de vos poubelles : une **récurrence** (chaque mercredi, un mercredi sur deux, le 1er lundi du mois…), un **calendrier** existant, ou des **dates à la main**. Il annonce la **prochaine collecte**, sait quand une poubelle est **à sortir**, vous **prévient la veille** et retient qu'elle est **sortie**. La carte **HOLM Poubelles** affiche le tout avec des bacs à la couleur de vos poubelles et une **animation** au moment de les sortir.

### En bref

- 📅 **Dates de collecte réglées depuis la carte** (roue crantée) : récurrence, calendrier ou dates à la main, avec un aperçu des prochaines dates.
- 🔁 **Récurrences** : un ou plusieurs jours par semaine, toutes les 1 à 4 semaines, ou une fois par mois (1er, 2e, 3e, 4e ou dernier jour du mois).
- 🌿 **Mois de collecte** (déchets verts de mars à novembre…), **jours fériés décalés** au lendemain, **dates ajoutées** et **dates annulées**.
- 🔔 **Rappel la veille** à l'heure choisie, **relance** si la poubelle n'est pas sortie, rappel le matin même en option. Activable **poubelle par poubelle**.
- ✅ **Bouton « C'est fait »** dans la notification, appui sur la carte, interrupteur ou automatisation : la poubelle est **sortie**, plus de relance.
- ✨ **Animation au choix pour la veille, le jour de collecte et une fois sortie** : 8 animations intégrées, et toutes les ambiances de [HOLM FX](https://github.com/kaaribou/holm-fx-card) si elle est installée.
- 📷 **Vérification par caméra** : la veille au soir, une tâche IA regarde la caméra ; les poubelles vues sont marquées sorties, sinon une alerte part avec la photo.
- 🖼️ **Votre propre image de bac**, à la place du dessin, poubelle par poubelle.
- 📥 **Reprise de vos calendriers** à l'installation : une poubelle par calendrier, convertie en récurrence quand les collectes sont régulières.
- 🌍 **8 langues** : français, anglais, allemand, espagnol, italien, néerlandais, portugais, polonais.

| La carte | Les états : sortie, demain, aujourd'hui (avec HOLM FX) |
|---|---|
| ![La carte HOLM Poubelles](docs/images/carte.png) | ![Les états des poubelles](docs/images/apercu-etats.png) |

### 🆕 Nouveautés de la 1.4.1

- 🔒 **La photo de la caméra n'est plus publique** ([#10](https://github.com/kaaribou/holm-bins/issues/10)) : elle était enregistrée dans `www`, donc lisible par n'importe qui connaissant l'adresse, sans connexion (Spook le signalait). Elle est maintenant rangée dans le dossier privé `.storage/holm_bins/` de Home Assistant et servie seulement aux utilisateurs connectés, ou par une adresse signée qui expire : 1 h pour la carte, 24 h pour la notification et l'évènement. L'ancienne photo de `www/holm_bins/` est effacée au démarrage.
- Mise à jour : **redémarrez Home Assistant**, puis rafraîchissez le navigateur (Ctrl+F5).

### Nouveautés de la 1.4.0

- 🎨 **Icône et couleur de la notification** ([#9](https://github.com/kaaribou/holm-bins/issues/9)) : dans l'onglet Rappels, choisissez l'icône (ou aucune) et sa couleur : **celle de la poubelle** (par défaut), une couleur personnalisée ou aucune. Sur iPhone, l'icône s'affiche en grand à côté de la notification. Voir [L'icône et la couleur de la notification](#licône-et-la-couleur-de-la-notification).
- Mise à jour : **redémarrez Home Assistant** (les notifications sont envoyées par l'intégration), puis rafraîchissez le navigateur (Ctrl+F5).

### Nouveautés de la 1.3.0

- 🏷️ **Titres des notifications personnalisables** : le titre du rappel (la veille et le matin) et celui de la relance, avec les mêmes variables que les textes. Voir [Les titres et textes des notifications](#les-titres-et-textes-des-notifications).
- 🔲 **Arrondi des bords** réglable : option `border_radius` dans la carte, ou variable de thème `holm-bins-border-radius` pour toutes vos cartes. Voir [Arrondi et espacement](#arrondi-et-espacement).
- 📱 **Moins de place perdue** : marges réduites en haut et en bas de la carte, surtout avec un titre, et nouvelle option **Espacement : Réduit** pour un gain de place maximal sur mobile.
- Mise à jour : **redémarrez Home Assistant** (les titres sont envoyés par l'intégration), puis rafraîchissez le navigateur (Ctrl+F5).

![Espacement normal (en haut) et réduit avec un arrondi de 24 px (en bas)](docs/images/espacement.png)

### Nouveautés de la 1.2.0

- 📅 **Un seul calendrier pour plusieurs poubelles** : un **mot-clé** par poubelle (« Ordures », « Tri »…) ne garde que les événements dont le nom le contient. Voir [Un calendrier commun à plusieurs poubelles](#un-calendrier-commun-à-plusieurs-poubelles).
- ✍️ **Textes des notifications personnalisables**, avec les variables `{{ poubelles }}` et `{{ date }}`, ou un `input_text`. Voir [Les textes des notifications](#les-textes-des-notifications).
- 🗂️ **Une carte par poubelle (ou par groupe)** : la roue crantée d'une carte limitée par « Poubelles affichées » ne montre que ses poubelles. Voir [Plusieurs cartes](#plusieurs-cartes).
- 🎨 **Fond de la carte** au choix (couleur ou variable de thème) avec l'option `background`.
- 🐞 Les boutons **Envoyer une notification de test** et **Vérifier maintenant** ne répondent plus « HOLM Poubelles n'est pas configuré », et les simples réglages s'appliquent sans recharger l'intégration.
- 🐞 La disposition **Compacte** est centrée dans la carte.

### Nouveautés de la 1.1.0

- 🖼️ **Image personnalisée du bac** : téléversez votre image depuis la carte (ou indiquez une adresse) pour remplacer le dessin. Voir [Image du bac](#image-du-bac).
- 📷 **Vérification par caméra** : la veille, à l'heure choisie, la caméra et une tâche IA vérifient que les poubelles sont sorties ; alerte avec la photo sinon. Voir [La vérification par caméra](#la-vérification-par-caméra).

---

## Installation

### Avec HACS (recommandé)

1. HACS → menu ⋮ → **Dépôts personnalisés** → ajoutez `https://github.com/kaaribou/holm-bins`, catégorie **Intégration**.
2. Recherchez **HOLM Poubelles** → **Télécharger**, puis redémarrez Home Assistant.

### Manuellement

Copiez `custom_components/holm_bins` dans le dossier `custom_components` de votre configuration, puis redémarrez Home Assistant.

## Configuration

**Paramètres → Appareils et services → Ajouter une intégration → HOLM Poubelles.**

1. **Calendriers à reprendre** (facultatif) : les calendriers dont le nom évoque les poubelles (poubelle, déchets, collecte, recyclage…) sont déjà cochés. Une poubelle est créée pour chacun, avec une couleur devinée d'après son nom (grise, jaune, verte, bleue, marron…).
2. **Convertir en récurrence quand c'est possible** : si les collectes d'un calendrier tombent toujours le même jour, toutes les N semaines, la poubelle utilise une récurrence que vous modifiez depuis la carte. Sinon elle continue de lire le calendrier.

Ensuite, **tout se règle depuis la carte** : ajoutez la carte HOLM Poubelles et ouvrez la roue crantée ⚙ (administrateurs).

## Entités

Chaque poubelle est un appareil, avec quatre entités (`<poubelle>` = identifiant tiré du nom, par exemple `poubelle_jaune`) :

| Entité | Valeur |
|---|---|
| `sensor.<poubelle>_prochaine_collecte` | Date de la prochaine collecte. Attributs : `jours`, `etat`, `sortie`, `a_sortir`, `prochaines_dates` (6 prochaines), `couleur`, `style`, `image`, `notification`, `animation_veille`, `animation_jour`, `animation_sortie`, `source` |
| `sensor.<poubelle>_jours` | Nombre de jours avant la collecte (0 = aujourd'hui) |
| `binary_sensor.<poubelle>_a_sortir` | Allumé la veille à partir de l'heure du rappel, et le jour de collecte jusqu'à l'heure de fin, tant que la poubelle n'est pas sortie |
| `switch.<poubelle>_sortie` | Poubelle sortie pour la prochaine collecte. Se remet à zéro tout seul après la collecte |

**L'attribut `etat`** vaut `plus_tard` (3 jours ou plus), `bientot` (après-demain), `veille` (demain), `aujourdhui`, `sortie` ou `aucune` (pas de collecte prévue).

**Le jour de collecte**, à l'heure de fin choisie (12:00 par défaut), la poubelle passe à la collecte suivante : la collecte est faite.

**Évènement** `holm_bins_a_sortir` à l'heure du rappel de la veille (`bins`, `names`, `date`), pour vos propres annonces (TTS, LaMetric…) :

```yaml
triggers:
  - trigger: event
    event_type: holm_bins_a_sortir
actions:
  - action: tts.speak
    target:
      entity_id: tts.google_fr
    data:
      media_player_entity_id: media_player.cuisine
      message: "Ce soir, sortez : {{ trigger.event.data.names | join(' et ') }}."
```

**Marquer une poubelle sortie** depuis une automatisation (détection caméra, capteur de position…) :

```yaml
actions:
  - action: switch.turn_on
    target:
      entity_id: switch.poubelle_jaune_sortie
```

**Action** `holm_bins.check_camera` : lance tout de suite la vérification par caméra (voir plus bas), avec le même effet qu'à l'heure prévue.

## Les rappels

Onglet **Rappels** des réglages de la carte :

| Réglage | Rôle | Par défaut |
|---|---|---|
| **Envoyer à** | Les services de notification qui reçoivent les rappels (📱 = application mobile Home Assistant) | aucun |
| **Icône et couleur de la notification** | L'icône affichée avec la notification et sa couleur, voir ci-dessous | `mdi:delete-empty`, couleur de la poubelle |
| **Rappel la veille à** | Heure du rappel « Ce soir : Poubelle Jaune et Poubelle Verte (collecte demain, mercredi 18/11) » | 19:00 |
| **Relance si pas sortie à** | Deuxième rappel, seulement pour les poubelles pas encore sorties (case à cocher pour l'activer) | 21:30 |
| **Rappel le matin de la collecte à** | Rappel le jour même, si la poubelle n'est toujours pas sortie (case à cocher) | désactivé |
| **Le jour de collecte, passer à la suivante à** | Heure à partir de laquelle la collecte du jour est considérée comme faite | 12:00 |
| **Titres et textes des notifications** | Vos propres titres (rappel et relance) et textes (veille, matin de la collecte, relance), voir ci-dessous. Vide = titre ou texte par défaut | vides |
| **Envoyer une notification de test** | Enregistre les réglages et envoie un message de test aux appareils cochés (avec votre titre et votre texte de la veille s'ils sont remplis) | |

Les poubelles d'une même collecte sont regroupées dans **une seule notification**. Sur l'application mobile, elle porte un bouton **« C'est fait »** : il marque ces poubelles comme sorties et la notification disparaît des autres appareils. Seules les poubelles dont **Notification de rappel** est cochée sont annoncées.

![Les réglages des rappels](docs/images/reglages-rappels.png)

### L'icône et la couleur de la notification

![L'icône et la couleur de la notification](docs/images/notification-icone.png)

- **Icône** : n'importe quelle icône `mdi:…` (l'aperçu s'affiche à gauche). Vide = pas d'icône : l'application affiche alors son icône habituelle.
- **Couleur** :
  - **Couleur de la poubelle** (par défaut) : la couleur de la première poubelle à sortir (gris, jaune, vert…), pour la reconnaître d'un coup d'œil ;
  - **Personnalisée** : une couleur au choix ;
  - **Aucune** : la couleur par défaut de l'application.
- **Sur iPhone**, l'icône s'affiche en grand à gauche de la notification, dans cette couleur. **Sur Android**, c'est la petite icône de la barre d'état, et la couleur teinte l'en-tête de la notification.
- La notification de test utilise aussi cette icône et cette couleur.

### Les titres et textes des notifications

En bas de l'onglet **Rappels**, deux champs de titre et trois zones de texte remplacent les titres et messages par défaut :

| Champ | Remplace | Par défaut |
|---|---|---|
| **Titre — la veille et le matin** | Le titre du rappel de la veille et du matin de la collecte | « 🗑️ Poubelles à sortir » |
| **Titre — relance** | Le titre de la relance | « ⏰ Rappel poubelles » |
| **La veille** | Le rappel de la veille | « Ce soir : {{ poubelles }} (collecte demain, {{ date }}). » |
| **Le matin de la collecte** | Le rappel du matin | « Aujourd'hui : {{ poubelles }} (collecte ce jour). » |
| **Relance** | La relance si la poubelle n'est pas sortie | « Pas encore sortie : {{ poubelles }}. » |

Le texte grisé dans chaque champ rappelle le titre ou le texte par défaut. Les titres et les textes acceptent les mêmes variables :

| Variable | Contenu | Exemple |
|---|---|---|
| `{{ poubelles }}` | Les poubelles concernées | « Poubelle Jaune et Verre » |
| `{{ date }}` | Le jour de la collecte | « mercredi 18/11 » |
| `{{ jour }}` | La date de la collecte au format AAAA-MM-JJ | « 2026-11-18 » |
| `{{ liste }}` | Les noms des poubelles, sous forme de liste | `['Poubelle Jaune', 'Verre']` |

Ce sont des **modèles Home Assistant** : vous pouvez lire n'importe quelle entité, par exemple un `input_text` que vous modifiez ailleurs :

```jinja
{{ states('input_text.message_poubelles') }} : {{ poubelles }}
```

Un titre au même format que vos autres notifications, par exemple : `🏠 Maison · {{ poubelles }}`.

Un modèle qui contient une erreur n'empêche pas le rappel : le texte par défaut est envoyé à sa place (et l'erreur est notée dans le journal) ; de même pour un titre. Le bouton « C'est fait » ne change pas. L'alerte de la caméra garde son propre titre.

![Les titres et textes des notifications](docs/images/textes-notifications.png)

## La vérification par caméra

Vous sortez les poubelles la veille au soir ? Une caméra qui voit l'entrée peut vérifier que c'est fait. Onglet **Caméra** des réglages de la carte :

| Réglage | Rôle | Par défaut |
|---|---|---|
| **Caméra** | La caméra qui voit l'endroit où les poubelles sont déposées. « Aucune » désactive la vérification | aucune |
| **Tâche IA** | L'entité de tâche IA de Home Assistant qui analyse la photo (Google Gemini, OpenAI, Ollama…). Vide : celle choisie par défaut dans Home Assistant | par défaut |
| **Heure de la vérification (la veille)** | Heure à laquelle la photo est prise, la veille de chaque collecte | 20:00 |
| **Alerter avec la photo si des poubelles ne sont pas vues** | Envoie l'alerte « 📷 Poubelles pas sorties » avec la photo et le bouton « C'est fait » | oui |
| **Alerte envoyée à** | Destinataires de l'alerte ; aucun coché = les destinataires des rappels | aucun |
| **Vérifier maintenant (test)** | Enregistre les réglages, prend une photo et interroge l'IA tout de suite, sans marquer de poubelle ni envoyer d'alerte | |
| **Dernière vérification** | La photo de la dernière vérification, son heure, les poubelles vues ✓ et pas vues ✗ (ou l'erreur rencontrée) | |

**Ce qui se passe** : la vérification ne porte que sur les poubelles à sortir et pas encore marquées sorties. La tâche IA reçoit la photo et la liste des poubelles (nom, couleur, style) et répond, pour chacune, si elle est visible. Les poubelles vues sont **marquées sorties** : plus de relance pour elles. Pour les autres, l'**alerte** part. Un évènement `holm_bins_verification` (`seen`, `missing`, `names_missing`, `image`, `error`) permet d'ajouter vos propres annonces (LaMetric, TTS…). La photo est enregistrée dans le dossier privé `.storage/holm_bins/derniere_verification.jpg` (pas dans `www` : elle n'est pas publique). Elle est lisible à l'adresse `/api/holm_bins/derniere_verification.jpg` par un utilisateur connecté ; l'`image` de l'évènement et celle de l'alerte sont une adresse signée valable 24 h, utilisable telle quelle dans une notification de l'application compagnon.

> Il faut une intégration qui fournit une **tâche IA** (*Paramètres → Appareils et services*, par exemple Google Gemini ou OpenAI). La qualité dépend de la caméra et de l'éclairage : de nuit, une caméra infrarouge rend les couleurs difficiles à distinguer.

```yaml
# Exemple : annoncer sur un autre appareil les poubelles que la caméra ne voit pas
triggers:
  - trigger: event
    event_type: holm_bins_verification
conditions:
  - condition: template
    value_template: "{{ trigger.event.data.missing | count > 0 }}"
actions:
  - action: notify.mobile_app_tablette
    data:
      message: "Pas encore sorties : {{ trigger.event.data.names_missing | join(', ') }}"
```

![L'onglet Caméra](docs/images/reglages-camera.png)

## La carte HOLM Poubelles

Ajoutée automatiquement aux ressources du tableau de bord : ajoutez la carte **HOLM Poubelles**.

```yaml
type: custom:holm-bins-card
title: Poubelles
layout: row          # row, list ou compact
```

### Ce que montre la carte

Pour chaque poubelle :

| Élément | Signification |
|---|---|
| **Le bac** | Dessiné à la couleur de la poubelle, dans le style choisi : bac roulant, bac de tri (symbole recyclage), bac biodéchets (feuille), bac papier / carton (carton), conteneur à verre (bouteille) ou sac. Ou votre propre image (voir [Image du bac](#image-du-bac)) |
| **Le nom** | Écrit dans la couleur de la poubelle |
| **Le délai** | « Dans 10 jours », « Demain », « Aujourd'hui », « Sortie ✓ » ou « Aucune collecte prévue ». Il prend la couleur de la poubelle la veille et le jour J, et devient vert une fois sortie |
| **La date** 📅 | Jour de la prochaine collecte (« mer. 18/11 ») |
| **La barre d'approche** | Se remplit à mesure que la collecte approche : vide juste après une collecte, pleine le jour J (calculée sur l'écart entre deux collectes) |
| **La coche verte** ✓ | La poubelle est sortie pour la prochaine collecte |
| **L'animation** | Celle choisie pour la veille, le jour de collecte ou une fois sortie (voir ci-dessous) |
| **La roue crantée** ⚙ | Ouvre les réglages sous la carte (administrateurs seulement) |

**Un appui sur une poubelle** la veille ou le jour J la marque **sortie** (ou annule). Le reste du temps, il ouvre le détail de la poubelle (option `tap_action`).

### Les animations

Chaque poubelle a trois animations, choisies dans ses réglages : **la veille (J-1)**, **le jour de collecte** et **une fois sortie**. « Aucune » laisse le bac immobile.

| Animation intégrée | Effet |
|---|---|
| Pulsation | Un halo de la couleur de la poubelle pulse autour de la case |
| Halo lumineux | Une lueur respire derrière le bac |
| Couvercle qui s'ouvre | Le couvercle se soulève régulièrement |
| Secousse | Le bac se dandine |
| Rebond | Le bac sautille |
| Contour clignotant | Un contour de la couleur de la poubelle clignote |
| Camion qui passe | Un petit camion traverse le bas de la case |
| Coche de réussite | La coche verte rebondit et une onde l'entoure (prévue pour « une fois sortie ») |

Avec une image personnalisée, « Couvercle qui s'ouvre » devient un léger balancement de l'image ; les autres animations restent les mêmes.

**Avec [HOLM FX](https://github.com/kaaribou/holm-fx-card)** installée, toutes ses ambiances (Jardin, Flammes, Radar, Étoiles dorées, Feux d'artifice…) s'ajoutent à la liste et s'affichent en fond de la case de la poubelle. Le bouton ▶ à côté de chaque animation la montre 8 secondes sur la carte. Les animations s'arrêtent si l'appareil demande à réduire les animations.

### Les réglages des poubelles (roue crantée ⚙)

Onglet **Poubelles** : une ligne par poubelle (couleur, nom, résumé des dates). Les flèches changent l'ordre d'affichage, un appui sur la ligne ouvre ses réglages :

| Réglage | Rôle |
|---|---|
| **Nom** | Nom affiché et nom de l'appareil |
| **Style du bac** | Forme et symbole du bac dessiné |
| **Image du bac** | **Dessin HOLM** (le bac dessiné à la couleur choisie) ou **Image personnalisée** (voir ci-dessous) |
| **Couleur** | 10 couleurs prêtes à l'emploi, ou n'importe quelle couleur avec le sélecteur |
| **Dates de collecte** | **Récurrence**, **Calendrier** (un calendrier Home Assistant : local, ICS, Google…) ou **Dates à la main** |
| **Calendrier** / **Mot-clé** | Source Calendrier : le calendrier à lire et, s'il sert à plusieurs poubelles, le mot que doit contenir le nom de l'événement (voir ci-dessous) |
| **Toutes les semaines** / **Une fois par mois** | Type de récurrence |
| **Jour(s)** | Un ou plusieurs jours de la semaine |
| **Fréquence** | Chaque semaine, ou toutes les 2, 3 ou 4 semaines |
| **Une date de collecte connue** | Pour les fréquences de 2 semaines ou plus : une date où la collecte a bien lieu, pour caler le rythme |
| **Le … / Jour** | Récurrence mensuelle : 1er, 2e, 3e, 4e ou dernier jour donné du mois |
| **Décaler au lendemain les jours fériés** | Jours fériés français (Pâques, Ascension, Pentecôte compris) |
| **Mois de collecte** | Mois où la collecte a lieu ; aucun mois coché = toute l'année |
| **Dates ajoutées** / **Dates annulées** | Collectes exceptionnelles en plus ou en moins |
| **Prochaines collectes** | Aperçu des 6 prochaines dates avec les réglages en cours, avant d'enregistrer |
| **Notification de rappel** | Inclure cette poubelle dans les rappels |
| **Animation la veille / le jour de collecte / une fois sortie** | Animation de chaque moment, et ▶ pour la voir sur la carte |
| **Supprimer cette poubelle** | Deux appuis pour confirmer ; ses entités sont retirées à l'enregistrement |

**Ajouter une poubelle** en crée une nouvelle (chaque semaine, le jour d'aujourd'hui). **Enregistrer** applique tout immédiatement, sans redémarrage.

![Les réglages d'une poubelle](docs/images/reglages-poubelles.png)

### Un calendrier commun à plusieurs poubelles

Toutes vos collectes sont dans **un même calendrier** (« Ordures ménagères » le mardi, « Tri sélectif » le jeudi…) ? Créez une poubelle par type de collecte, choisissez la source **Calendrier** et le même calendrier pour chacune, puis remplissez **Mot-clé dans le nom de l'événement** :

| Poubelle | Calendrier | Mot-clé | Événements retenus |
|---|---|---|---|
| Ordures | Collectes | `ordures` | « Ordures ménagères » |
| Tri | Collectes | `tri, recyclage` | « Tri sélectif », « Recyclage » |

- Les **majuscules et les accents** ne comptent pas.
- Le mot est cherché en **début de mot** : `tri` trouve « Tri sélectif » mais pas « Patrimoine ».
- **Plusieurs mots** séparés par des virgules : l'un ou l'autre suffit.
- **Mot-clé vide** : tous les événements du calendrier comptent (comme avant).
- Sous le champ, **Événements du calendrier** liste les noms trouvés dans le calendrier : un appui en fait le mot-clé.
- L'aperçu **Prochaines collectes** se met à jour pendant la saisie.

Dans la liste des poubelles, le résumé devient « Calendrier Collectes · « ordures » ».

![Le mot-clé d'un calendrier commun](docs/images/mot-cle.png)

### Image du bac

Dans les réglages d'une poubelle, choisissez **Image personnalisée** :

- **Téléverser une image** : choisissez un fichier sur votre appareil. Il est enregistré dans Home Assistant (comme les images des cartes Image) et sert aussitôt d'image au bac.
- ou indiquez une **adresse** : `/local/images/ma-poubelle.png` pour un fichier du dossier `www`, ou une adresse `https://…`.
- L'**aperçu** à gauche montre l'image retenue. Revenir sur **Dessin HOLM** retire l'image.

Une image **PNG ou SVG au fond transparent**, à peu près carrée, donne le meilleur rendu. Elle garde la coche verte « sortie », le délai, la date et les animations.

### Options de la carte

| Option | Description | Par défaut |
|---|---|---|
| `language` | Langue de la carte : `fr`, `en`, `de`, `es`, `it`, `nl`, `pt`, `pl` | celle du profil |
| `title` | Titre au-dessus des poubelles | aucun |
| `background` | Fond de la carte : une couleur (`#1e3a5f`), un dégradé ou une variable de thème (`var(--primary-color)`, `var(--card-background-color)`…) | celui du thème |
| `border_radius` | Arrondi des bords de la carte : `16px`, `16` ou `0` (angles droits). Voir [Arrondi et espacement](#arrondi-et-espacement) | celui du thème |
| `spacing` | `normal` ou `compact` (espacement réduit : moins de marge autour de la carte, du titre et des poubelles, bacs un peu plus petits) | `normal` |
| `layout` | `row` (côte à côte), `list` (une par ligne) ou `compact` (pastilles centrées : bac et délai seulement, idéal pour une barre de navigation) | `row` |
| `bins` | Liste des poubelles à afficher (identifiants), dans cet ordre. Limite aussi la roue crantée à ces poubelles (voir [Plusieurs cartes](#plusieurs-cartes)) | toutes |
| `sort` | `date` : la prochaine collecte d'abord | ordre des réglages |
| `hide_after` | Masquer les poubelles dont la collecte est dans plus de N jours (0 = jamais) | `0` |
| `tap_action` | `out` (marquer sortie la veille et le jour J, sinon détails), `more-info` ou `none` | `out` |
| `show_date` | Afficher la date | `true` |
| `show_progress` | Afficher la barre d'approche | `true` |
| `fx` | Utiliser les ambiances HOLM FX choisies | `true` |
| `show_settings` | Bouton ⚙ Réglages (administrateurs seulement) | `true` |

L'éditeur visuel est disponible.

### Arrondi et espacement

- **Arrondi des bords** (`border_radius`, champ « Arrondi des bords » de l'éditeur) : vide, la carte prend l'arrondi de votre thème. Pour régler toutes vos cartes HOLM Poubelles d'un coup, ajoutez la variable dans votre thème :

  ```yaml
  mon_theme:
    holm-bins-border-radius: 16px
  ```

  L'option de la carte l'emporte sur la variable du thème, qui l'emporte sur l'arrondi des cartes du thème (`ha-card-border-radius`).
- **Espacement** (`spacing`, champ « Espacement ») : **Normal**, ou **Réduit (gain de place)** pour mobile : marges de la carte et du titre resserrées, poubelles plus proches du titre et bacs un peu plus petits en rangée.

![Espacement normal (en haut) et réduit avec un arrondi de 24 px (en bas)](docs/images/espacement.png)

### Plusieurs cartes

Une carte pour la poubelle d'ordures, une autre pour le tri ? Dans l'éditeur de chaque carte, cochez ses poubelles dans **Poubelles affichées** :

```yaml
type: custom:holm-bins-card
title: Tri
bins:
  - tri
background: var(--primary-color)
```

- La carte n'affiche que ces poubelles.
- Sa **roue crantée** n'affiche, elle aussi, que ces poubelles. Un bandeau le rappelle en haut de l'onglet Poubelles, avec le lien **Voir toutes les poubelles** pour les retrouver toutes (et **Seulement celles de cette carte** pour revenir).
- Les onglets **Rappels** et **Caméra** restent communs à toutes les cartes : ce sont les réglages de l'intégration.
- Une poubelle **ajoutée** depuis une carte limitée n'y apparaît qu'une fois ajoutée à **Poubelles affichées** dans l'éditeur de la carte (un message le rappelle sous la nouvelle poubelle).

![La roue crantée d'une carte limitée à certaines poubelles](docs/images/carte-filtree.png)

## Bon à savoir

- **Vous aviez des capteurs modèles « Poubelle … »** : ils continuent de fonctionner, les entités de HOLM Poubelles ont des noms différents (`_prochaine_collecte`, `_jours`…). Supprimez-les quand vous n'en avez plus besoin.
- **Source Calendrier** : le calendrier est relu toutes les heures et dès qu'il change. Les mois de collecte et les dates ajoutées ou annulées s'appliquent aussi.
- **Les notifications** utilisent les services `notify.*` : application mobile, mais aussi e-mail, Telegram… (le bouton « C'est fait » n'existe que sur l'application mobile).

## FAQ

**Une collecte tombe un jour férié et n'est pas décalée.** Cochez *Décaler au lendemain les jours fériés* (récurrences uniquement), ou ajoutez et annulez la date à la main.

**La poubelle reste « Aujourd'hui » toute la journée.** Réglez l'heure *Le jour de collecte, passer à la suivante à* dans l'onglet Rappels.

**Je ne reçois pas de rappel.** Cochez au moins un appareil dans *Envoyer à*, vérifiez *Notification de rappel* sur la poubelle, et essayez *Envoyer une notification de test*.

**« HOLM Poubelles n'est pas chargé »** s'affiche dans les réglages. L'intégration n'est pas installée ou n'a pas démarré : vérifiez-la dans *Paramètres → Appareils et services → HOLM Poubelles* (et le journal). Avant la 1.2.0, ce message pouvait aussi apparaître à tort sur les boutons de test : mettez à jour.

**Toutes mes collectes sont dans un seul calendrier.** Utilisez un [mot-clé par poubelle](#un-calendrier-commun-à-plusieurs-poubelles).

---

## Un petit merci ?

L'intégration vous plaît ? Vous pouvez m'offrir une bière 🍺

[![Offrez-moi une bière](https://img.shields.io/badge/Offrez--moi_une_bi%C3%A8re-PayPal-0070ba?logo=paypal&logoColor=white)](https://paypal.me/kaaribou)

---

## Licence

Code : licence **MIT** — © kaaribou. Voir le [CHANGELOG](CHANGELOG.md).

Fait partie de **HOLM — Home Orchestration & Living Management** : la gestion et l'orchestration intelligente de la maison.

Les autres projets : [Volets HOLM](https://github.com/kaaribou/volets-holm) · [Climat HOLM](https://github.com/kaaribou/climat-holm) · [Carburant HOLM](https://github.com/kaaribou/carburant-holm) · [Commandes à la maison HOLM](https://github.com/kaaribou/commandes-holm) · [HOLM LaMetric](https://github.com/kaaribou/lametric-holm) · [HOLM My Menu](https://github.com/kaaribou/holm-mymenu) · [HOLM Lektrico](https://github.com/kaaribou/lektrico-holm) · [HOLM GitHub](https://github.com/kaaribou/github-holm) · [HOLM Cars](https://github.com/kaaribou/holm-cars) · [HOLM HP/HC](https://github.com/kaaribou/holm-tarif) · [HOLM Navbar Card](https://github.com/kaaribou/holm-navbar-card) · [HOLM Climate Card](https://github.com/kaaribou/climate-card-holm) · [HOLM Music Card](https://github.com/kaaribou/holm-music-card) · [HOLM Sentinel Card](https://github.com/kaaribou/holm-sentinel-card) · [HOLM Security Card](https://github.com/kaaribou/holm-security-card) · [HOLM Recordings Card](https://github.com/kaaribou/holm-recordings-card) · [HOLM Covers Card](https://github.com/kaaribou/holm-covers-card) · [HOLM Runtime Card](https://github.com/kaaribou/holm-runtime-card) · [HOLM Power Flow Card](https://github.com/kaaribou/holm-power-flow-card) · [HOLM Energy Cards](https://github.com/kaaribou/holm-energy-cards) · [HOLM Radiator Card](https://github.com/kaaribou/holm-radiator-card) · [HOLM Floor Card](https://github.com/kaaribou/holm-floor-card) · [HOLM Ecojoko Card](https://github.com/kaaribou/holm-ecojoko-card) · [HOLM Smoke Card](https://github.com/kaaribou/holm-smoke-card) · [HOLM Family Card](https://github.com/kaaribou/holm-family-card) · [HOLM Live Power Card](https://github.com/kaaribou/holm-live-power-card) · [HOLM Solar Optimizer Card](https://github.com/kaaribou/holm-solar-optimizer-card) · [HOLM Govee Light Card](https://github.com/kaaribou/holm-govee-light-card) · [HOLM Leapmotor Card](https://github.com/kaaribou/holm-leapmotor-card).
