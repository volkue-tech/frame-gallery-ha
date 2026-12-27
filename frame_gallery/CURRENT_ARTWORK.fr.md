# Archive · jusqu’à b19 · Œuvre actuelle et mode arrière-plan facultatif

> **Dernier envoi** — L’aperçu, le titre et l’artiste correspondent au dernier envoi réussi. Ils ne suivent pas le diaporama du téléviseur. Si votre script utilise déjà `hassio.app_stdin`, laissez `background_mode` activé. L’application attend alors une commande d’envoi. L’ancienne carte en direct reste en pause. Pour une nouvelle installation, suivez le guide standard.
>
> [Installation](SETUP.fr.md)

<details>
<summary>Archive · jusqu’à b19</summary>

> **0.1.0b19 — confirmation facultative des œuvres inchangées (D-247/D-250/D-252).** NOUVEAU : `confirm_current_artwork`, expérimental et désactivé par défaut ; exige le mode arrière-plan et l'entité Samsung existante `resume_state_entity`. Seule une session Art vérifiée et autorisée séparément peut confirmer mode/ID sur la MÊME connexion, au maximum quatre GET par minute. Aucune nouvelle connexion, autorisation de démarrage/reprise, commande image/alimentation/mode ni répétition aveugle. Les lectures valides conservent les données artiste/titre/aperçu encore fraîches. Arrêt/menu/veille, données HA/preuves/horloge périmées ou échec ferment la session. Limite de huit heures maintenue ; après déconnexion, une nouvelle autorisation indépendante est nécessaire. Ancien `current_state_refresh` et lecture initiale restent suspendus. `standby_resume` b18 reste séparé/désactivé : observer 30 s d'arrêt puis 10 s d'allumage récent stable, six tentatives/heure maximum espacées de 60 s. Même les lectures peuvent affecter le micrologiciel ou la veille ; aucune garantie de non-réveil. Cartes/scripts/données/droits compatibles. [Preuves et limites b19](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA19_VALIDATION.md).

Depuis 0.1.0b17 : [aperçu facultatif de l’œuvre actuelle](CURRENT_PREVIEW.fr.md). Les cartes existantes restent inchangées. [Validation b17 et limites](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA17_VALIDATION.md).

[English](CURRENT_ARTWORK.md) | [Deutsch](CURRENT_ARTWORK.de.md) | Français | [Español](CURRENT_ARTWORK.es.md) | [Italiano](CURRENT_ARTWORK.it.md)

**Correction historique du parseur b16 — actualisation suspendue en b17 :** l'actualisation facultative accepte les vraies réponses
`artmode_status` / `current_artwork`, avec contrôle strict de l'ID de requête.
Aucun nouveau réglage, connexion, format d'association ou changement de carte.

**Bêta publique 0.1.0b17 : expérimental et désactivé par défaut.** Les cartes b7/b8/b9/b10/b11/b12/b13/b16 restent utilisables. Aucun nouvel assistant, clé API, extension HACS, privilège spécial ou autre app n'est nécessaire sur Home Assistant Green/OS.

[Rapport historique b16](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA16_VALIDATION.md) · [Sources historiques correspondantes](https://github.com/volkue-tech/frame-gallery-ha/releases/tag/sources-v0.1.0b16).

Même une connexion en lecture peut réveiller un TV. Les tests contrôlés couvrent des changements automatiques et un épisode de veille naturelle sur un Frame, pas tous les modèles ou firmwares. Laissez le mode désactivé si ce risque est inacceptable.

## Mémoire automatique des œuvres

### Synchronisation au démarrage et après veille — b12, facultatif

<details>
<summary>Comportement historique b12–b16 — suspendu en b17, pas des instructions actuelles</summary>

Après un ancien envoi Frame Gallery réussi, activez le **mode arrière-plan** et
indiquez dans **Synchroniser au démarrage / après veille** (`resume_state_entity`) l'entité
Samsung HA existante de ce TV (`media_player` ou `remote`). Son ID est dans
Paramètres → Appareils et services → Entités. Redémarrez ensuite l'app. Aucun
nouvel assistant, envoi d'image ou changement de carte n'est nécessaire.

Le premier état HA en cache à chaque démarrage ainsi configuré autorise **une
seule lecture initiale s'il indique `on`**, même inchangé depuis des heures.
Identité, mode Art, ID et image sont vérifiés avant toute attribution ; aucune
image n'est envoyée. Un premier résultat absent, invalide, futur, `off`, inconnu
ou en erreur consomme cette possibilité ; les `on` suivants ne la répètent pas.

**Fenêtre de démarrage — b13 :** une fenêtre fixe de dix secondes donne
la priorité à une demande de nouvelle œuvre acceptée sur la lecture initiale
automatique. L'acceptation annule la possibilité initiale restante avant l'envoi,
même si celui-ci échoue ensuite ou ne trouve aucune œuvre (`no_match`). Seul un
envoi réussi et valide peut alors ouvrir sa propre session de lecture. Sans
demande acceptée, la synchronisation initiale autonome reste possible après la
fenêtre si l'état HA en cache reste valide et `on`. Les règles ultérieures de
reprise après une véritable transition `off`/`on` restent inchangées.

Cette fenêtre limitée ne peut pas anticiper des scripts arbitrairement retardés.
Si un récepteur autonome a déjà démarré, un envoi ultérieur doit d'abord l'arrêter
et attendre sa fin. Les tests hors ligne de ce correctif n'apportent aucune
nouvelle preuve matérielle contre un réveil du TV ou un changement de mode.

La surveillance de reprise lit cet état HA en cache toutes les cinq secondes ;
elle est distincte des vérifications facultatives du socket Art ci-dessous.
Un `off` observé puis
un `on` plus récent de 30 secondes au maximum permettent une nouvelle lecture.
Les deux chemins partagent six essais par heure glissante **dans ce processus**.
Doublons, anciennes transitions et lacunes n'autorisent pas de répétition. Un
refus d'authentification bloque les lectures automatiques du processus. Un
redémarrage est une nouvelle possibilité, pas une limite persistante entre
redémarrages ; évitez les boucles de redémarrage.

HA `on` ne prouve pas le mode Art. La connexion peut réveiller le TV ou changer
son mode ; ce nouveau chemin est simulé hors ligne, sans nouvelle validation
matérielle. Laissez vide pour désactiver. Une app arrêtée ne suit aucun réveil.
Les limites d'affichage de 90 secondes et 15 minutes restent inchangées.

</details>

**0.1.0b18 — reprise facultative et limitée après veille (D-247/D-250).** Les anciens réglages n'autorisent toujours pas de lecture automatique : `current_state_refresh` et la lecture au démarrage lorsque le TV est déjà allumé restent suspendus. Le NOUVEAU `standby_resume` est désactivé par défaut ; il exige le mode arrière-plan et l'entité Samsung existante `resume_state_entity`. L'application active doit observer 30 secondes d'arrêt continu, puis un allumage réellement récent et stable pendant 10 secondes, avant une seule revalidation du téléviseur et de l'image. Au maximum six tentatives par heure, espacées d'au moins 60 secondes, même après un redémarrage normal. La reprise n'ajoute aucune commande d'image, d'alimentation ou de mode, aucun nouvel appairage ni répétition aveugle. Une déconnexion sans nouvel arrêt exige un nouveau cycle complet. Les effets physiques de connexion restent incertains : aucune garantie de non-réveil. Cartes/scripts conservés. [Carte d'état complète facultative](CURRENT_STATUS.fr.md) · [aperçu actuel](CURRENT_PREVIEW.fr.md) · [preuves et limites b18](https://github.com/volkue-tech/frame-gallery-ha/blob/main/BETA18_VALIDATION.md).

Chaque envoi sélectionné avec succès enregistre automatiquement l'ID TV, le titre, l'artiste et la source, même avec le mode arrière-plan **désactivé**. Aucun ID à saisir. L'association dépend de l'identité réelle du TV, pas seulement de son adresse IP. Le même ID sur un autre TV ne désigne pas la même œuvre. Un nouvel envoi réussi remplace l'ancienne association pour ce TV/ID.

Les données privées de l'app survivent aux mises à jour normales. Réinitialiser l'historique de sélection ne supprime pas les associations ; désinstaller avec suppression des données les efface. Gardez une sauvegarde avant réinstallation. Limite : les 2 048 dernières associations et 32 MiB, plus une sauvegarde. La référence est un petit échantillon RGB de 64×36 pixels, pas une archive haute résolution. Les anciennes associations vérifiées par image restent compatibles.

Les anciennes images, les envois d'autres apps et les envois sans identité TV stable restent inconnus. Aucun artiste deviné ni reconnaissance cloud.

### Actualisation facultative de l'état actuel — b16

<details>
<summary>Lectures historiques par minute — suspendues en b17, même si enregistrées comme actives</summary>

`current_state_refresh` est une option distincte, **désactivée par défaut**, qui
nécessite `background_mode`. Elle autorise au maximum une vérification en lecture
de la cohérence du mode Art actuel et de l'ID d'image par période de 60 secondes,
sur le **socket Art déjà connecté**. Elle vise à rétablir artiste/titre connus
après le menu du TV ou la reprise du diaporama, même si l'image reste identique.
Aucune nouvelle connexion ni commande d'image, d'alimentation ou de mode.
Une image inconnue reste non identifiée ; aucun titre n'est inventé ou repris
de l'image précédente.

Une preuve fraîche et validée `current_state_read` est valable 90 secondes.
Les ID dupliqués, pongs ou notifications de mode actif ne la renouvellent pas à eux seuls.

Avec cette option, `off` ou `nav` du canal Art conserve **le même socket** ; ces
états ne sont pas une veille physique. Hors mode Art, titre et artiste sont
masqués. Les vérifications continuent même sans notification de retour : dans
la même limite d'une fois par minute, seul le mode est lu tant qu'il n'est pas
actif. Les ID d'image ne sont demandés qu'après un nouveau résultat `on` ; un cycle
de menu seul ne confirme aucune œuvre. Si la session voit d'abord `off` ou `nav`,
la preuve initiale unique par miniature attend le mode Art `on` sur ce socket ;
elle n'est pas répétée. La veille, un état HA « off » observé ou une connexion
fermée termine toujours la session, sans nouveau socket ni reconnexion aveugle.

Même sur ce socket, les requêtes peuvent perturber la veille automatique.
Laissez l'option désactivée si ce risque est inacceptable. Les tests hors ligne
ne garantissent ni compatibilité des firmwares ni absence de réveil.
Les cartes et scripts existants n'ont pas besoin de modification.

</details>

## Activer la carte facultative

1. Conservez caméra, minuteur, cartes et ID `script.frame_gallery_new_artwork`.
2. Activez le **mode arrière-plan**, puis redémarrez l'app. Démarrer/Arrêter contrôle le service, pas l'image. En b17, ni le démarrage ni HA `on` ne contactent le TV, même avec les options de reprise/actualisation enregistrées. L'entité Samsung facultative peut uniquement arrêter l'observation.
3. Remplacez uniquement le contenu du script par le [script d'envoi complet](examples/background-send-script.yaml). Adaptez le slug et le minuteur si nécessaire. Les cartes existantes fonctionnent ; remplacez les appels directs à `hassio.app_start` par le script.
4. Avec le mode Art visiblement actif, demandez explicitement une nouvelle œuvre via le script. Seul un nouvel envoi réussi autorise une session passive expérimentale. Démarrer le service ou Actualiser ne lit pas l'image déjà affichée. Après le menu/mode TV, la veille ou une perte de connexion, aucune reprise automatique : un nouvel envoi explicite réussi est nécessaire.
5. Ajoutez une carte manuelle avec le YAML **complet** ci-dessous.

La carte image/couleur/artiste existante montre le **dernier aperçu envoyé**, pas une capture en direct. Cette carte native supplémentaire sépare les informations actuelles.

La carte inchangée ci-dessous conserve un ancien texte d'aide `validation_required` sur la lecture initiale. Ce chemin est suspendu en b17 : il faut désormais un nouvel envoi explicite réussi ; configurer une entité ne lance aucune lecture.

```yaml
type: markdown
title: Frame Gallery — Œuvre actuelle
content: >-
  {% set item = states.sensor.frame_gallery_current_artwork %}
  {% if item is not defined or item is none %}
  Aucune information actuelle disponible.
  {% elif item.state == 'artwork' and
      as_timestamp(now()) - as_timestamp(item.last_reported, 0) <
      (900 if item.attributes.get('confirmation_method') == 'slideshow_events' else 90) %}
  **{{ item.attributes.get('display_title', '') }}**

  {{ item.attributes.get('display_artist', '') }}

  {{ item.attributes.get('display_source', '') }}

  Dernière confirmation: {{ as_local(item.last_reported).strftime('%H:%M:%S') }}
  {% elif item.state == 'validation_required' %}
  En attente d'une vérification autorisée. Vérifiez les réglages arrière-plan/entité et le journal ; la lecture initiale configurée ne nécessite aucune nouvelle image.
  {% elif item.state == 'checking' %}
  Image actuelle non confirmée. En attente d'une preuve d'image ou de diaporama valide.
  {% elif item.state == 'unidentified' %}
  Aucune association enregistrée pour cette œuvre.
  {% else %}
  Œuvre actuelle non confirmée. TV indisponible ou session suspendue.
  {% endif %}
```

## Confirmation et limites

En b17, un nouvel envoi explicite réussi peut démarrer une session Art passive.
La comparaison initiale de miniature confirme une œuvre connue pendant 90 secondes ;
une nouvelle séquence complète (`image_selected`, `auto_rotation_image_changed`
du même ID, puis mode Art `on` en cinq secondes) est valable au plus 15 minutes.
Doublons, pongs et mode actif seul ne renouvellent rien. Une image fixe devient
donc non confirmée ; une ID inconnue n'emprunte jamais les données d'une autre œuvre.

Il n'y a aucune lecture par minute ni connexion automatique au démarrage/réveil,
même avec les options enregistrées. Menu/mode TV, veille, perte de connexion et
erreurs peuvent terminer la session ; aucune reconnexion ne suit. L'entité Samsung
en cache sert uniquement à arrêter. Actualiser traite les événements déjà reçus,
sans nouvelle requête TV. Une session dure au plus huit heures. La connexion peut
elle-même avoir des effets : aucune garantie de non-réveil. Cartes, scripts et
associations existants restent compatibles.

<details>
<summary>Détails historiques b10–b16 de confirmation/reprise — les chemins suspendus ne sont pas des instructions b17</summary>

**Reprise historique b10 — événements seuls (`current_state_refresh` désactivé) :** une séquence incomplète de
notifications reconnues du diaporama masque les informations actuelles et
attend une nouvelle séquence complète sur la même connexion. Elle ne confirme
aucune œuvre et ne déclenche aucune requête supplémentaire. Les messages
inconnus ou incorrects, la veille, le mode TV et la perte de connexion terminent
toujours la session. Des codes fixes dans le journal distinguent les erreurs de
démarrage, réception, décodage et processus isolé, sans messages bruts ni
identifiants secrets. Le démarrage b12 et la fenêtre b13 n'ont pas de nouvelle validation TV ou veille.

Avec `current_state_refresh` activé, les notifications structurellement valides
mais non reconnues et `off`/`nav` du canal Art masquent les informations tout en
conservant le même socket selon les règles limitées ci-dessus. Elles ne
confirment aucune œuvre et n'autorisent aucune nouvelle connexion. La veille
physique, le refus d'authentification, des données de protocole mal formées et
un transport fermé terminent toujours la session.

Dans le journal, `event sequence incomplete` signifie que les données sont
masquées et que la même connexion attend, sans confirmer d'œuvre.
`event session stopped: reason=...; no reconnect` signifie que la session est
terminée, sans répétition immédiate. Pour signaler un problème, indiquez ce
code fixe, la version de l'app et le modèle du TV, jamais de jetons ni de données TV brutes.

Chaque session dure au maximum huit heures. En mode événements seuls
(`current_state_refresh` désactivé), veille, mode TV ou erreur peuvent l'arrêter
plus tôt. Les exceptions facultatives et arrêts définitifs ci-dessus restent applicables. Un nouveau processus configuré ou une transition HA fraîche ci-dessus peut autoriser une nouvelle lecture ; un envoi explicite réussi peut également ouvrir une session.

Après une lecture initiale et une comparaison locale d'image, une seule connexion écoute la séquence observée : `image_selected`, `auto_rotation_image_changed` du même ID, puis mode Art `on`, en cinq secondes. Avec `current_state_refresh` désactivé, aucune requête répétée, nouvelle miniature ou reconnexion dans cette session. Son activation permet seulement les vérifications limitées ci-dessus, pas de nouvelles miniatures ou connexions. Un événement utilise l'association d'envoi ou d'image vérifiée de ce TV ; un ID inconnu efface le texte.

La preuve initiale dure 90 secondes. La séquence complète dure au maximum **15 minutes**, adaptée au diaporama testé de dix minutes. Doublons, pongs et mode actif ne la renouvellent pas. Des cycles plus longs peuvent laisser des interruptions ; les changements manuels ne produisent pas forcément cette séquence. Le modèle peut ajouter environ une minute de retard.

Si l'actualisation est désactivée ou sans nouvelle vérification réussie, une
image fixe inchangée peut redevenir non confirmée après 90 secondes.
Le correctif de démarrage seul ne prolonge pas la preuve et n'interroge pas le TV en boucle pour
maintenir artificiellement une légende actuelle.

**Événements seuls (`current_state_refresh` désactivé) :** Veille, mode TV, déconnexion, événement invalide ou échec de publication suspend/arrête sans reconnexion immédiate. Avec l'option activée, les règles limitées du même socket et les arrêts définitifs ci-dessus s'appliquent. Après la fin effective d'une session, sans l'option de reprise ci-dessus, un nouvel envoi explicite en mode Art visible reste nécessaire. L'action manuelle Actualiser traite seulement les événements déjà reçus. Aucune commande d'alimentation, Wake-on-LAN, sélection d'image ou changement de mode n'est envoyée ; la connexion elle-même peut toutefois avoir des effets indésirables.

Les ID enregistrés sont des correspondances historiques, pas une vérification continue des pixels. Une réutilisation externe d'ID non observée ne peut pas être exclue. Une comparaison initiale contradictoire bloque la légende enregistrée. Aucune garantie générale de non-réveil ou de firmware (D-235).

Le capteur est un état publié par l'app, pas une intégration d'appareil enregistrée. Il peut manquer après un redémarrage de Core. Les données périmées/suspendues masquent le titre. Pour revenir au mode ponctuel : désactivez le mode, redémarrez et restaurez le script initial. N'effacez pas l'historique ou les identités pour forcer la connexion.

</details>

</details>
