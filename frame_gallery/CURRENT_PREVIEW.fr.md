# Archive · jusqu’à b19 · Aperçu de l’œuvre actuelle

> **Dernier envoi** — L’aperçu, le titre et l’artiste correspondent au dernier envoi réussi. Ils ne suivent pas le diaporama du téléviseur. Si votre script utilise déjà `hassio.app_stdin`, laissez `background_mode` activé. L’application attend alors une commande d’envoi. L’ancienne carte en direct reste en pause. Pour une nouvelle installation, suivez le guide standard.
>
> [Installation](SETUP.fr.md)

<details>
<summary>Archive · jusqu’à b19</summary>

> **0.1.0b19 — confirmation facultative des œuvres inchangées (D-247/D-250/D-252).** NOUVEAU : `confirm_current_artwork`, expérimental et désactivé par défaut ; exige le mode arrière-plan et l'entité Samsung existante `resume_state_entity`. Seule une session Art vérifiée et autorisée séparément peut confirmer mode/ID sur la MÊME connexion, au maximum quatre GET par minute. Aucune nouvelle connexion, autorisation de démarrage/reprise, commande image/alimentation/mode ni répétition aveugle. Les lectures valides conservent les données artiste/titre/aperçu encore fraîches. Arrêt/menu/veille, données HA/preuves/horloge périmées ou échec ferment la session. Limite de huit heures maintenue ; après déconnexion, une nouvelle autorisation indépendante est nécessaire. Ancien `current_state_refresh` et lecture initiale restent suspendus. `standby_resume` b18 reste séparé/désactivé : observer 30 s d'arrêt puis 10 s d'allumage récent stable, six tentatives/heure maximum espacées de 60 s. Même les lectures peuvent affecter le micrologiciel ou la veille ; aucune garantie de non-réveil. Cartes/scripts/données/droits compatibles. [Preuves et limites b19](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA19_VALIDATION.md).

[English](CURRENT_PREVIEW.md) | [Deutsch](CURRENT_PREVIEW.de.md) | **Français** | [Español](CURRENT_PREVIEW.es.md) | [Italiano](CURRENT_PREVIEW.it.md)

**Bêta publique 0.1.0b17 — aperçu actuel séparé et facultatif.**

**Restriction de sécurité (D-247) :** le mode arrière-plan reste expérimental et
désactivé par défaut. Connexions automatiques au démarrage/réveil et lectures par
minute suspendues, même avec les options enregistrées. Seul un nouvel envoi
explicite réussi peut démarrer l'observation passive du diaporama. Une image
inchangée expire ; aucune reprise automatique après menu/mode TV, veille ou perte
de connexion. La connexion peut encore affecter le TV : aucune garantie de
non-réveil. Lire d'abord la [configuration et les limites](CURRENT_ARTWORK.fr.md).

La carte d’image existante reste celle de la dernière œuvre envoyée. Cette carte facultative affiche un aperçu enregistré uniquement lorsque le titre et l’artiste actuels sont confirmés récemment. Ce n’est pas une capture en direct.

1. Conserver la configuration actuelle, les cartes et les scripts. Aucune nouvelle option d’app, permission spéciale, extension HACS ou modification de configuration.yaml.
2. Après un envoi réussi avec cette version, un petit JPEG est enregistré automatiquement, même en mode ponctuel. L’affichage actuel nécessite l’observateur facultatif existant. Les anciennes images du TV ne sont pas récupérées automatiquement ; aucune requête TV supplémentaire.
3. Après l’initialisation du service en arrière-plan, ajouter l’intégration Local File dans Paramètres → Appareils et services. Nom : `Frame Gallery Current Preview` ; chemin : `/media/frame_gallery/preview/current.jpg`. Ne pas remplacer l’ancienne caméra Local File.
4. Vérifier l’ID réel de la nouvelle caméra. L’exemple utilise `camera.frame_gallery_current_preview` ; adapter uniquement `camera_entity` si nécessaire. Ajouter la carte manuelle complète ci-dessous.

```yaml
type: markdown
title: Frame Gallery — Œuvre actuelle
content: >-
  {% set item = states.sensor.frame_gallery_current_artwork %}
  {% set camera_entity = 'camera.frame_gallery_current_preview' %}
  {% if item is defined and item is not none %}
    {% set age = as_timestamp(now()) - as_timestamp(item.last_reported, 0) %}
  {% else %}
    {% set age = -1 %}
  {% endif %}
  {% if item is defined and item is not none and item.state == 'artwork'
      and age >= 0 and age <
      (900 if item.attributes.get('confirmation_method') == 'slideshow_events' else 90) %}
    {% set picture = state_attr(camera_entity, 'entity_picture') %}
    {% if item.attributes.get('preview_available', false)
        and picture is string and picture
        and state_attr(camera_entity, 'file_path') == '/media/frame_gallery/preview/current.jpg'
        and states(camera_entity) not in ['unknown', 'unavailable'] %}
      {% set separator = '&' if '?' in picture else '?' %}
  <img src="{{ (picture ~ separator ~ 'fg=' ~ item.attributes.get('preview_sha256', '')) | e }}" alt="Œuvre actuelle">

    {% else %}
  Aucun aperçu enregistré pour cette œuvre ; les données de l’artiste restent disponibles.

    {% endif %}
  **{{ item.attributes.get('display_title', '') }}**

  {{ item.attributes.get('display_artist', '') }}

  {{ item.attributes.get('display_source', '') }}

  Dernière confirmation: {{ as_local(item.last_reported).strftime('%H:%M:%S') }}
  {% else %}
  Aucune œuvre confirmée récemment.
  {% endif %}
```

Les aperçus sont limités à 640×360 pixels et 32 KiB de JPEG. Le cache privé est limité à 128 MiB, surcharge comprise, et 4 096 entrées ; l’éviction ne supprime ni associations ni historique. Pas d’aperçu inventé pour une image inconnue, ancienne, rejetée ou évincée. Le manque d’espace ou une erreur du cache ne doit pas bloquer les métadonnées.

Utiliser la carte complète avec contrôle de fraîcheur, pas une caméra seule : après un arrêt brutal, le fichier peut conserver sa dernière image, mais la carte masque les preuves périmées. La disponibilité est désactivée dans HA avant le changement de fichier et réactivée après une écriture atomique vérifiée. L’empreinte évite le cache du navigateur ; ce n’est pas une nouvelle observation TV. latest.jpg et les cartes existantes restent inchangés. Aucun téléchargement d’aperçu TV, reconnaissance cloud ou nouvelle connexion.

[Guide de l’œuvre actuelle](CURRENT_ARTWORK.fr.md)

**0.1.0b18 — reprise facultative et limitée après veille (D-247/D-250).** Les anciens réglages n'autorisent toujours pas de lecture automatique : `current_state_refresh` et la lecture au démarrage lorsque le TV est déjà allumé restent suspendus. Le NOUVEAU `standby_resume` est désactivé par défaut ; il exige le mode arrière-plan et l'entité Samsung existante `resume_state_entity`. L'application active doit observer 30 secondes d'arrêt continu, puis un allumage réellement récent et stable pendant 10 secondes, avant une seule revalidation du téléviseur et de l'image. Au maximum six tentatives par heure, espacées d'au moins 60 secondes, même après un redémarrage normal. La reprise n'ajoute aucune commande d'image, d'alimentation ou de mode, aucun nouvel appairage ni répétition aveugle. Une déconnexion sans nouvel arrêt exige un nouveau cycle complet. Les effets physiques de connexion restent incertains : aucune garantie de non-réveil. Cartes/scripts conservés. [Carte d'état complète facultative](CURRENT_STATUS.fr.md) · [aperçu actuel](CURRENT_PREVIEW.fr.md) · [preuves et limites b18](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA18_VALIDATION.md).

</details>
